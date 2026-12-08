"""Content-based furniture recommendation service using furniture_catalog.parquet."""

from __future__ import annotations

import math
import os
from typing import Any

import pandas as pd

from backend.features.furniture.catalog_service import (
    IMAGES_ROOT,
    UI_CATEGORY_NAMES,
    get_catalog_subset,
    resolve_image_url,
)
from backend.features.furniture.prediction_service import (
    _parse_dim,
    _parse_pos_int,
    predict_furniture_price,
)

_resolve_image_url = resolve_image_url


def _compute_spec_score(df: pd.DataFrame, payload: dict[str, Any]) -> pd.Series:
    """Score each candidate row by specification match (prioritized before price)."""
    score = pd.Series(0.0, index=df.index)

    sub = (payload.get("subcategory") or "").strip()
    if sub:
        score += (df["sub_category"] == sub).astype(float) * 4.0

    ftype = (payload.get("furniture_type") or "").strip()
    if ftype and ftype != "Same":
        score += (df["furniture_type"] == ftype).astype(float) * 3.5

    mat = (payload.get("material") or "").strip().lower()
    if mat and mat != "other":
        mat_match = (
            (df["primary_material"].str.lower() == mat)
            | df["materials_text"].str.lower().str.contains(mat, regex=False, na=False)
        )
        score += mat_match.astype(float) * 3.0

    uph = (payload.get("upholstery_material") or "").strip().lower()
    if uph and uph != "none":
        score += (df["upholstery_material"] == uph).astype(float) * 2.5

    fin = (payload.get("finish_type") or "").strip().lower()
    if fin and fin != "standard":
        score += (df["finish_type"] == fin).astype(float) * 2.0

    color = (payload.get("color") or "").strip().lower()
    if color and color != "unknown":
        col_match = (
            (df["color_spec"].fillna("").str.lower() == color)
            | df["clean_title"].str.lower().str.contains(color, regex=False, na=False)
        )
        score += col_match.astype(float) * 2.0

    bed_sz = (payload.get("bed_size") or "").strip().lower()
    if bed_sz and bed_sz != "none":
        score += (df["bed_size"] == bed_sz).astype(float) * 3.0

    firm = (payload.get("mattress_firmness") or "").strip().lower()
    if firm and firm != "none":
        score += (df["mattress_firmness"] == firm).astype(float) * 2.5

    cfg = (payload.get("configuration") or "").strip().lower()
    if cfg and cfg != "standard":
        score += df["configuration"].str.contains(cfg, regex=False, na=False).astype(float) * 2.5

    for count_key in ("n_seats", "n_doors", "n_drawers", "n_shelves"):
        raw_val = payload.get(count_key)
        if raw_val not in (None, "", 0, "0"):
            ival = _parse_pos_int(raw_val, 0)
            score += (df[count_key] == ival).astype(float) * 2.0

    if payload.get("has_storage"):
        score += (df["has_storage"] == 1).astype(float) * 1.5

    rng = (payload.get("product_range") or "").strip().upper()
    if rng and rng != "UNKNOWN":
        score += (df["product_range"].str.upper() == rng).astype(float) * 2.0

    dims = []
    for k in ("width", "depth", "height"):
        d = _parse_dim(payload.get(k), k)
        if d is not None:
            dims.append(d)
    if dims:
        target_max = max(dims)
        rel_diff = (df["dim_max"] - target_max).abs() / max(target_max, 1.0)
        score += (rel_diff <= 0.25).fillna(False).astype(float) * 1.5

    return score


def recommend_furniture(
    payload: dict[str, Any],
    limit: int = 4,
    offset: int = 0,
    sort_by: str = "match",
) -> dict[str, Any]:
    """Return paginated furniture recommendations prioritizing spec match then price closeness."""
    if not isinstance(payload, dict):
        raise ValueError("Request payload must be a JSON object.")
    category_id = payload.get("category")
    if not isinstance(category_id, str) or category_id not in UI_CATEGORY_NAMES:
        raise ValueError(f"Invalid or missing 'category': {category_id}")

    limit = max(1, min(int(limit), 100))
    offset = max(0, int(offset))
    sort_by = (sort_by or "match").strip().lower()
    subcategory = (payload.get("subcategory") or "").strip() or None
    furniture_type = (payload.get("furniture_type") or "").strip() or None

    # Validate dimensions and count fields up front even if predicted_price_egp was supplied
    for dim_key in ("width", "depth", "height"):
        _parse_dim(payload.get(dim_key), dim_key)
    for count_key in ("n_seats", "n_pieces", "n_doors", "n_drawers", "n_shelves"):
        _parse_pos_int(payload.get(count_key), 0)

    pred_price = payload.get("predicted_price_egp")
    if pred_price is None or pred_price == "":
        pred_price = predict_furniture_price(payload)["predicted_price_egp"]
    else:
        if isinstance(pred_price, bool):
            raise ValueError("Field 'predicted_price_egp' cannot be boolean.")
        pred_price = float(pred_price)
        if not math.isfinite(pred_price) or pred_price < 0:
            raise ValueError("Field 'predicted_price_egp' must be a non-negative finite number.")

    cat_df = get_catalog_subset(category_id, None).copy()
    if cat_df.empty:
        return {
            "predicted_price_egp": round(pred_price, 2),
            "recommendations": [],
            "total_matches": 0,
            "offset": offset,
            "limit": limit,
            "has_more": False,
            "fallback_used": True,
        }

    sub_df = cat_df[cat_df["sub_category"] == subcategory].copy() if subcategory else cat_df.copy()
    if furniture_type and furniture_type != "Same" and not sub_df.empty:
        ft_df = sub_df[sub_df["furniture_type"] == furniture_type]
        if not ft_df.empty:
            sub_df = ft_df

    fallback_used = False
    if sub_df.empty:
        candidates = cat_df
        fallback_used = True
    else:
        strict_mask = pd.Series(True, index=sub_df.index)
        mat = (payload.get("material") or "").strip().lower()
        if mat and mat != "other":
            strict_mask &= (
                (sub_df["primary_material"].str.lower() == mat)
                | sub_df["materials_text"].str.lower().str.contains(mat, regex=False, na=False)
            )
        color = (payload.get("color") or "").strip().lower()
        if color and color != "unknown":
            strict_mask &= (
                (sub_df["color_spec"].fillna("").str.lower() == color)
                | sub_df["clean_title"].str.lower().str.contains(color, regex=False, na=False)
            )
        bed_sz = (payload.get("bed_size") or "").strip().lower()
        if bed_sz and bed_sz != "none":
            strict_mask &= sub_df["bed_size"] == bed_sz
        uph = (payload.get("upholstery_material") or "").strip().lower()
        if uph and uph != "none":
            strict_mask &= sub_df["upholstery_material"] == uph
        firm = (payload.get("mattress_firmness") or "").strip().lower()
        if firm and firm != "none":
            strict_mask &= sub_df["mattress_firmness"] == firm

        if strict_mask.sum() > 0:
            candidates = sub_df[strict_mask].copy()
        else:
            candidates = sub_df
            fallback_used = bool(
                (mat and mat != "other")
                or (color and color != "unknown")
                or (bed_sz and bed_sz != "none")
                or (uph and uph != "none")
                or (firm and firm != "none")
            )

    candidates = candidates.copy()
    candidates["spec_score"] = _compute_spec_score(candidates, payload)
    candidates["price_diff"] = (candidates["price_egp"] - pred_price).abs()

    if sort_by == "price_asc":
        sort_cols, sort_asc = ["price_egp", "spec_score"], [True, False]
    elif sort_by == "price_desc":
        sort_cols, sort_asc = ["price_egp", "spec_score"], [False, False]
    elif sort_by == "closest_price":
        sort_cols, sort_asc = ["price_diff", "spec_score"], [True, False]
    else:
        sort_cols, sort_asc = ["spec_score", "price_diff"], [False, True]

    ranked_all = (
        candidates
        .sort_values(by=sort_cols, ascending=sort_asc)
        .drop_duplicates(subset=["product_id"])
        .drop_duplicates(subset=["product_group_id"], keep="first")
    )
    total_matches = int(len(ranked_all))
    ranked = ranked_all.iloc[offset : offset + limit]

    recommendations = []
    for _, row in ranked.iterrows():
        dims_display = row["dimensions_str"] if row["dimensions_str"] else (
            row["bed_size"].title() if row["bed_size"] != "none" else "Standard"
        )
        specs_parts = [str(row["primary_material"])]
        if row["color_spec"]:
            specs_parts.append(str(row["color_spec"]))
        if dims_display != "Standard":
            specs_parts.append(dims_display)
        if row["n_seats"] > 0:
            specs_parts.append(f"{int(row['n_seats'])}-seat")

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
            "specifications": " · ".join(specs_parts),
            "image_url": _resolve_image_url(row["primary_image"]),
            "price_egp": round(float(row["price_egp"]), 2),
            "price_usd": round(float(row["price"]), 2),
            "product_url": str(row["source_url"]),
            "match_score": round(float(row["spec_score"]), 2),
        })

    return {
        "predicted_price_egp": round(pred_price, 2),
        "recommendations": recommendations,
        "total_matches": total_matches,
        "offset": offset,
        "limit": limit,
        "has_more": (offset + len(recommendations)) < total_matches,
        "fallback_used": fallback_used,
    }
