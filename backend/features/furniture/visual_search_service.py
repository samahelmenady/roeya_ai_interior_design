"""Deep-learning visual search & furniture classification using output_dl artifacts."""

from __future__ import annotations

import io
import json
import os
import threading
from functools import lru_cache
from typing import Any

import numpy as np
import pandas as pd
from PIL import Image, ImageOps

from backend.core.config import ROOT_DIR
from backend.utils.image_utils import MAX_IMAGE_BYTES
from backend.features.furniture.catalog_service import (
    _build_dimensions_display,
    _build_specs_summary,
    load_furniture_catalog,
    resolve_image_url,
)

OUTPUT_DL_DIR = os.path.join(ROOT_DIR, "output_dl")
CLASS_NAMES_PATH = os.path.join(OUTPUT_DL_DIR, "class_names.json")
SEARCH_TFLITE_PATH = os.path.join(OUTPUT_DL_DIR, "model_search.tflite")
FALLBACK_TFLITE_PATH = os.path.join(OUTPUT_DL_DIR, "model.tflite")
EMBEDDINGS_PATH = os.path.join(OUTPUT_DL_DIR, "catalog_embeddings.npz")
ALLOWED_PIL_FORMATS = {"JPEG", "PNG", "WEBP"}


class NonFurnitureImageError(ValueError):
    """Raised when the uploaded photo does not appear to contain recognizable furniture."""

    def __init__(
        self,
        message: str,
        *,
        message_ar: str,
        predicted_class: dict[str, Any] | None = None,
        top_predictions: list[dict[str, Any]] | None = None,
    ) -> None:
        super().__init__(message)
        self.message_ar = message_ar
        self.predicted_class = predicted_class
        self.top_predictions = top_predictions or []

DL_CLASS_LABELS: dict[str, dict[str, str]] = {
    "sofas_armchairs": {"en": "Sofas & Armchairs", "ar": "الكنب والكراسي"},
    "beds_mattresses": {"en": "Beds & Mattresses", "ar": "الأسرّة والمراتب"},
    "tables_chairs_outdoor": {"en": "Tables, Chairs & Outdoor", "ar": "الطاولات والكراسي والأثاث الخارجي"},
    "cabinets_storage": {"en": "Storage, Kitchen & Bathroom", "ar": "التخزين والمطابخ والحمامات"},
    "office_furniture": {"en": "Office Furniture", "ar": "أثاث المكاتب"},
    "kids_furniture": {"en": "Kids Furniture", "ar": "أثاث الأطفال"},
    "lighting": {"en": "Lighting", "ar": "الإضاءة"},
    "rugs_textiles": {"en": "Rugs & Textiles", "ar": "السجاد والمفروشات"},
    "home_decor": {"en": "Home Decor", "ar": "ديكور المنزل"},
}

_INTERPRETER_LOCK = threading.Lock()


def _create_tflite_interpreter(model_path: str):
    try:
        from ai_edge_litert.interpreter import Interpreter
        return Interpreter(model_path=model_path)
    except ImportError:
        import tensorflow as tf
        return tf.lite.Interpreter(model_path=model_path)


@lru_cache(maxsize=1)
def _load_class_meta() -> dict[str, Any]:
    if not os.path.exists(CLASS_NAMES_PATH):
        raise FileNotFoundError(f"DL class metadata not found: {CLASS_NAMES_PATH}")
    with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as fh:
        return json.load(fh)


@lru_cache(maxsize=1)
def _load_interpreter_bundle() -> tuple[Any, dict[str, Any], int, int | None]:
    model_path = SEARCH_TFLITE_PATH if os.path.exists(SEARCH_TFLITE_PATH) else FALLBACK_TFLITE_PATH
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"DL TFLite model not found: {model_path}")

    interpreter = _create_tflite_interpreter(model_path)
    interpreter.allocate_tensors()

    input_detail = interpreter.get_input_details()[0]
    output_details = interpreter.get_output_details()

    probs_idx = None
    emb_idx = None
    num_classes = len(_load_class_meta()["class_ids"])
    for detail in output_details:
        shape = list(detail.get("shape", []))
        if len(shape) == 2 and shape[1] == num_classes:
            probs_idx = int(detail["index"])
        elif len(shape) == 2 and shape[1] > num_classes:
            emb_idx = int(detail["index"])

    if probs_idx is None:
        probs_idx = int(output_details[0]["index"])

    return interpreter, input_detail, probs_idx, emb_idx


@lru_cache(maxsize=1)
def _load_catalog_index() -> tuple[pd.DataFrame, np.ndarray | None, dict[str, int]]:
    df = load_furniture_catalog().copy()
    if not os.path.exists(EMBEDDINGS_PATH):
        return df, None, {}

    data = np.load(EMBEDDINGS_PATH, allow_pickle=False)
    embs = data["embeddings"].astype(np.float32)
    pids = [str(p) for p in data["product_ids"]]
    pid_to_row = {pid: i for i, pid in enumerate(pids)}

    # Keep catalog aligned with precomputed embeddings order
    df["_emb_idx"] = df["product_id"].map(pid_to_row)
    df = df[df["_emb_idx"].notna()].copy()
    df["_emb_idx"] = df["_emb_idx"].astype(int)
    df = df.sort_values("_emb_idx").reset_index(drop=True)
    aligned_embs = embs[df["_emb_idx"].to_numpy()]
    df = df.drop(columns=["_emb_idx"])
    return df, aligned_embs, pid_to_row


def _preprocess_image_bytes(image_bytes: bytes, img_size: int) -> np.ndarray:
    if not image_bytes:
        raise ValueError("Uploaded image is empty.")
    if len(image_bytes) > MAX_IMAGE_BYTES:
        raise ValueError("Image file is too large (max 10 MB).")
    try:
        with Image.open(io.BytesIO(image_bytes)) as probe:
            fmt = (probe.format or "").upper()
            if fmt not in ALLOWED_PIL_FORMATS:
                raise ValueError(
                    f"Unsupported image format '{fmt or 'unknown'}'. Please upload a JPG, PNG, or WebP image."
                )
            probe.verify()

        with Image.open(io.BytesIO(image_bytes)) as im:
            im.load()
            im = ImageOps.exif_transpose(im).convert("RGB")
            resized = im.resize((img_size, img_size), Image.Resampling.BILINEAR)
            arr = np.asarray(resized, dtype=np.float32)
            return np.expand_dims(arr, axis=0)
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError(f"Could not read uploaded image: {exc}") from exc


def _run_dl_inference(image_bytes: bytes) -> tuple[np.ndarray, np.ndarray | None]:
    meta = _load_class_meta()
    img_size = int(meta.get("img_size", 160))
    inp_tensor = _preprocess_image_bytes(image_bytes, img_size)

    interpreter, input_detail, probs_idx, emb_idx = _load_interpreter_bundle()
    with _INTERPRETER_LOCK:
        interpreter.set_tensor(input_detail["index"], inp_tensor)
        interpreter.invoke()
        probs = interpreter.get_tensor(probs_idx)[0].astype(np.float32)
        emb = interpreter.get_tensor(emb_idx)[0].astype(np.float32) if emb_idx is not None else None

    if emb is not None:
        norm = float(np.linalg.norm(emb))
        if norm > 1e-8:
            emb = emb / norm
    return probs, emb


def search_by_image(
    image_bytes: bytes,
    limit: int = 10,
    offset: int = 0,
    selected_class: str | None = None,
) -> dict[str, Any]:
    """Classify an uploaded furniture photo and return visually similar unique products."""
    limit = max(1, min(int(limit), 50))
    offset = max(0, int(offset))

    meta = _load_class_meta()
    class_ids: list[str] = list(meta["class_ids"])
    backend_map: dict[str, list[str]] = dict(meta["backend_categories"])
    low_conf_thresh = float(meta.get("low_confidence_threshold", 0.5))

    probs, query_emb = _run_dl_inference(image_bytes)

    sorted_indices = np.argsort(probs)[::-1]
    top_predictions = []
    for idx in sorted_indices[:3]:
        cid = class_ids[int(idx)]
        labels = DL_CLASS_LABELS.get(cid, {"en": cid, "ar": cid})
        top_predictions.append({
            "class_id": cid,
            "name_en": labels["en"],
            "name_ar": labels["ar"],
            "confidence": round(float(probs[int(idx)]), 4),
            "backend_categories": backend_map.get(cid, []),
        })

    top_pred = top_predictions[0]
    low_confidence = top_pred["confidence"] < low_conf_thresh

    active_class = selected_class if (selected_class and selected_class in backend_map) else top_pred["class_id"]
    if selected_class and selected_class in backend_map:
        allowed_ui_cats = set(backend_map[selected_class])
    elif not low_confidence:
        allowed_ui_cats = set(backend_map.get(top_pred["class_id"], []))
    elif top_pred["confidence"] >= 0.28:
        allowed_ui_cats = set(backend_map.get(top_pred["class_id"], [])) | set(
            backend_map.get(top_predictions[1]["class_id"], [])
        )
    else:
        allowed_ui_cats = set()

    df, aligned_embs, _ = _load_catalog_index()
    if allowed_ui_cats:
        mask = df["ui_category_id"].isin(allowed_ui_cats).to_numpy()
    else:
        mask = np.ones(len(df), dtype=bool)

    cand_df = df[mask].copy()
    if cand_df.empty:
        cand_df = df.copy()
        mask = np.ones(len(df), dtype=bool)

    # Map each UI category to the predicted DL class probability for tie-breaking / multi-class boost
    ui_cat_prob: dict[str, float] = {}
    for idx, cid in enumerate(class_ids):
        p_val = float(probs[idx])
        for ui_cat in backend_map.get(cid, []):
            ui_cat_prob[ui_cat] = max(ui_cat_prob.get(ui_cat, 0.0), p_val)

    cand_df["_cat_prob"] = cand_df["ui_category_id"].map(ui_cat_prob).fillna(0.0).astype(float)

    if aligned_embs is not None and query_emb is not None:
        cand_embs = aligned_embs[mask]
        sim_scores = cand_embs @ query_emb
        max_sim = float(np.max(sim_scores)) if len(sim_scores) else 0.0
        if not selected_class and (
            (top_pred["confidence"] < 0.28 and max_sim < 0.85)
            or (low_confidence and top_pred["confidence"] < 0.40 and max_sim < 0.60)
        ):
            raise NonFurnitureImageError(
                "Could not recognize a furniture item in this photo. Please upload a clearer photo of furniture or decor.",
                message_ar="لم يتم التعرف على قطعة أثاث واضحة في هذه الصورة. يرجى رفع صورة أوضح للأثاث أو الديكور.",
                predicted_class=top_pred,
                top_predictions=top_predictions,
            )
        cand_df["_sim_score"] = sim_scores.astype(float)
        cand_df["_rank_score"] = cand_df["_sim_score"] + 0.12 * cand_df["_cat_prob"]
    else:
        cand_df["_sim_score"] = cand_df["_cat_prob"]
        cand_df["_rank_score"] = cand_df["_cat_prob"]

    ranked_all = (
        cand_df
        .sort_values(by=["_rank_score", "_sim_score", "price_egp"], ascending=[False, False, True])
        .drop_duplicates(subset=["product_id"])
        .drop_duplicates(subset=["product_group_id"], keep="first")
    )

    total_matches = int(len(ranked_all))
    ranked = ranked_all.iloc[offset : offset + limit]

    recommendations = []
    for _, row in ranked.iterrows():
        dims_display = _build_dimensions_display(row)
        specs_summary = _build_specs_summary(row, dims_display)
        recommendations.append({
            "product_id": str(row["product_id"]),
            "product_group_id": str(row["product_group_id"]),
            "product_base_name": str(row["product_base_name"]),
            "variant_label": str(row["variant_label"]),
            "name": str(row["clean_title"]),
            "category": str(row["sub_category"]),
            "furniture_type": str(row["furniture_type"]),
            "material": str(row["primary_material"]),
            "dimensions": dims_display,
            "specifications": specs_summary,
            "image_url": resolve_image_url(row["primary_image"]),
            "price_egp": round(float(row["price_egp"]), 2),
            "price_usd": round(float(row["price"]), 2),
            "product_url": str(row["source_url"]),
            "match_score": round(float(row["_sim_score"]), 4),
            "similarity_score": round(float(row["_sim_score"]), 4),
        })

    return {
        "predicted_class": top_pred,
        "active_class": active_class,
        "top_predictions": top_predictions,
        "low_confidence": low_confidence,
        "low_confidence_threshold": low_conf_thresh,
        "visual_embeddings_active": aligned_embs is not None and query_emb is not None,
        "recommendations": recommendations,
        "total_matches": total_matches,
        "offset": offset,
        "limit": limit,
        "has_more": (offset + len(recommendations)) < total_matches,
    }
