"""Build `output_dl/model_search.tflite` and `output_dl/catalog_embeddings.npz`
from the trained `output_dl/model.keras` ensemble for fast CPU visual search.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageOps
from sklearn.decomposition import TruncatedSVD

_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT_DIR not in sys.path:
    sys.path.insert(0, _ROOT_DIR)

from backend.core.config import DATA_IKEA_DIR, ROOT_DIR
from backend.features.furniture.catalog_service import load_furniture_catalog

OUTPUT_DL_DIR = os.path.join(ROOT_DIR, "output_dl")
KERAS_MODEL_PATH = os.path.join(OUTPUT_DL_DIR, "model.keras")
CLASS_NAMES_PATH = os.path.join(OUTPUT_DL_DIR, "class_names.json")
SEARCH_TFLITE_PATH = os.path.join(OUTPUT_DL_DIR, "model_search.tflite")
EMBEDDINGS_PATH = os.path.join(OUTPUT_DL_DIR, "catalog_embeddings.npz")
IMAGES_ROOT = os.path.join(DATA_IKEA_DIR, "images")

EMBED_DIM = 512
BATCH_SIZE = 128


def _preprocess_image(full_path: str, img_size: int) -> np.ndarray | None:
    try:
        with Image.open(full_path) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            arr = np.asarray(im.resize((img_size, img_size), Image.Resampling.BILINEAR), dtype=np.float32)
            return arr
    except Exception:
        return None


def main() -> None:
    import tensorflow as tf
    from tensorflow import keras

    with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as fh:
        meta = json.load(fh)
    img_size = int(meta.get("img_size", 160))

    print(f"Loading Keras ensemble from {KERAS_MODEL_PATH}...")
    ensemble = keras.models.load_model(KERAS_MODEL_PATH, compile=False)

    # Extract penultimate GlobalAveragePooling2D layers from each branch
    branch_models = [l for l in ensemble.layers if isinstance(l, keras.Model)]
    if len(branch_models) < 2:
        raise RuntimeError(f"Expected 2 branch models inside ensemble, found {len(branch_models)}")

    gap_outputs = []
    prob_outputs = []
    inp = keras.Input(shape=(img_size, img_size, 3), dtype="float32", name="image_input")
    for bm in branch_models:
        gap_layer = next(
            (l for l in reversed(bm.layers) if isinstance(l, keras.layers.GlobalAveragePooling2D)),
            None,
        )
        if gap_layer is None:
            raise RuntimeError(f"GlobalAveragePooling2D not found in branch {bm.name}")
        dual_bm = keras.Model(
            inputs=bm.inputs,
            outputs=[gap_layer.output, bm.output],
            name=f"{bm.name}_dual",
        )
        feat, branch_probs = dual_bm(inp, training=False)
        feat_norm = keras.layers.UnitNormalization(axis=-1, name=f"{bm.name}_l2")(feat)
        gap_outputs.append(feat_norm)
        prob_outputs.append(branch_probs)

    concat_feat = keras.layers.Concatenate(axis=-1, name="concat_feat")(gap_outputs)
    raw_feat_model = keras.Model(inputs=inp, outputs=concat_feat, name="raw_visual_features")

    # Load all UI catalog products and their local images
    df = load_furniture_catalog().copy()
    valid_rows = []
    for idx, row in df.iterrows():
        rel = str(row.get("primary_image") or "").lstrip("/")
        if not rel:
            continue
        full_path = os.path.join(IMAGES_ROOT, rel)
        if os.path.isfile(full_path):
            valid_rows.append((idx, full_path))

    print(f"Extracting raw 2560-d DL features for {len(valid_rows):,} catalog images...")
    raw_embeddings = np.zeros((len(valid_rows), int(concat_feat.shape[-1])), dtype=np.float32)
    keep_indices = []

    batch_imgs = []
    batch_slots = []
    for pos, (df_idx, full_path) in enumerate(valid_rows):
        arr = _preprocess_image(full_path, img_size)
        if arr is None:
            continue
        keep_indices.append(pos)
        batch_imgs.append(arr)
        batch_slots.append(pos)
        if len(batch_imgs) >= BATCH_SIZE:
            preds = raw_feat_model.predict(np.stack(batch_imgs, axis=0), verbose=0)
            for s, v in zip(batch_slots, preds):
                raw_embeddings[s] = v
            batch_imgs.clear()
            batch_slots.clear()
            if (pos + 1) % 2560 == 0:
                print(f"  Processed {pos + 1:,} / {len(valid_rows):,}")

    if batch_imgs:
        preds = raw_feat_model.predict(np.stack(batch_imgs, axis=0), verbose=0)
        for s, v in zip(batch_slots, preds):
            raw_embeddings[s] = v

    kept_df_indices = [valid_rows[pos][0] for pos in keep_indices]
    raw_embeddings = raw_embeddings[keep_indices]
    kept_df = df.loc[kept_df_indices].reset_index(drop=True)

    # Fit TruncatedSVD to compress 2560-d -> 512-d cleanly and bake projection into TFLite
    print(f"Fitting TruncatedSVD ({raw_embeddings.shape[1]} -> {EMBED_DIM})...")
    svd = TruncatedSVD(n_components=EMBED_DIM, random_state=42)
    svd.fit(raw_embeddings[: min(len(raw_embeddings), 12000)])
    proj_matrix = svd.components_.T.astype(np.float32)  # shape (2560, 512)
    explained = float(svd.explained_variance_ratio_.sum())
    print(f"Explained variance ratio ({EMBED_DIM} dims): {explained:.3f}")

    reduced = raw_embeddings @ proj_matrix
    norms = np.linalg.norm(reduced, axis=1, keepdims=True)
    norms = np.maximum(norms, 1e-8)
    catalog_embs_f16 = (reduced / norms).astype(np.float16)

    # Save catalog embeddings index (fixed-width Unicode arrays so allow_pickle=False works)
    np.savez_compressed(
        EMBEDDINGS_PATH,
        embeddings=catalog_embs_f16,
        product_ids=np.asarray(kept_df["product_id"].astype(str).tolist(), dtype=np.str_),
        product_group_ids=np.asarray(kept_df["product_group_id"].astype(str).tolist(), dtype=np.str_),
        ui_category_ids=np.asarray(kept_df["ui_category_id"].astype(str).tolist(), dtype=np.str_),
    )
    emb_mb = os.path.getsize(EMBEDDINGS_PATH) / (1024 * 1024)
    print(f"Saved {EMBEDDINGS_PATH} ({len(kept_df):,} items, {emb_mb:.2f} MB)")

    # Build single-pass dual-output Keras model (probs + 512-d L2 embedding) and export to TFLite
    probs_out = keras.layers.Average(name="probs")(prob_outputs)
    proj_layer = keras.layers.Dense(
        EMBED_DIM,
        use_bias=False,
        trainable=False,
        name="svd_projection",
    )
    proj_feat = proj_layer(concat_feat)
    proj_layer.set_weights([proj_matrix])
    emb_out = keras.layers.UnitNormalization(axis=-1, name="embedding")(proj_feat)

    search_model = keras.Model(
        inputs=inp,
        outputs={"probs": probs_out, "embedding": emb_out},
        name="furniture_visual_search",
    )
    saved_tmp = os.path.join(OUTPUT_DL_DIR, "_tmp_saved_search")
    search_model.export(saved_tmp)
    converter = tf.lite.TFLiteConverter.from_saved_model(saved_tmp)
    tflite_bytes = converter.convert()
    Path(SEARCH_TFLITE_PATH).write_bytes(tflite_bytes)

    import shutil
    shutil.rmtree(saved_tmp, ignore_errors=True)

    tflite_mb = os.path.getsize(SEARCH_TFLITE_PATH) / (1024 * 1024)
    print(f"Saved dual-output TFLite model: {SEARCH_TFLITE_PATH} ({tflite_mb:.2f} MB)")


if __name__ == "__main__":
    main()
