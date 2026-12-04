"""Price prediction service wrapping the final 24-feature CatBoost UI pipeline."""

from __future__ import annotations

import os
from functools import lru_cache
from typing import Any

import joblib
import numpy as np
import pandas as pd

from backend.core.config import MODELS_DIR
from backend.features.furniture.catalog_service import (
    UI_CATEGORY_NAMES,
    get_catalog_subset,
)

MODEL_PATH = os.path.join(MODELS_DIR, "furniture_price_prediction_ui", "best_model.joblib")

UI_TO_DEFAULT_TOP_CATEGORY = {
    "sofas_armchairs": "Sofas & armchairs",
    "beds_mattresses": "Beds & mattresses",
    "tables_chairs": "Tables & chairs",
    "storage_organization": "Storage & organization",
    "office_furniture": "Desk & desk chairs",
    "kitchen_furniture": "Kitchen, appliances & supplies",
    "bathroom_furniture": "Bathroom: furniture, supplies & more",
    "outdoor_furniture": "Outdoor",
    "kids_furniture": "Baby & kids",
    "lighting": "Lighting",
    "rugs_textiles": "Home textiles",
    "home_decor": "Home decor & accessories",
}

UI_FEATURE_COLUMNS = [
    "dim_max",
    "dim_min",
    "dim_product",
    "n_dims",
    "is_combo",
    "category_depth",
    "width",
    "depth",
    "height",
    "n_seats",
    "n_pieces",
    "n_doors",
    "n_drawers",
    "n_shelves",
    "has_storage",
    "top_category",
    "sub_category",
    "furniture_type",
    "product_range",
    "bed_size",
    "primary_material",
    "color_spec",
    "cat_level_5",
    "secondary_material",
    "upholstery_material",
    "finish_type",
    "mattress_firmness",
    "configuration",
]


@lru_cache(maxsize=1)
def load_price_model():
    """Load the saved final CatBoost UI pipeline once."""
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")
    return joblib.load(MODEL_PATH)


def _resolve_hierarchy(category_id: str, subcategory: str | None, furniture_type: str | None) -> tuple[str, str, int, str]:
    subset = get_catalog_subset(category_id, subcategory)
    if furniture_type and not subset.empty:
        ft_sub = subset[subset["furniture_type"] == furniture_type]
        if not ft_sub.empty:
            subset = ft_sub

    if not subset.empty:
        top_cat = str(subset["top_category"].mode().iloc[0])
        cat_depth = int(round(subset["category_depth"].median()))
        lvl5 = str(subset["cat_level_5"].mode().iloc[0])
    else:
        top_cat = UI_TO_DEFAULT_TOP_CATEGORY.get(category_id, "Storage & organization")
        cat_depth = 6
        lvl5 = "Same"

    sub_cat = subcategory or top_cat
    return top_cat, sub_cat, cat_depth, lvl5


def _parse_pos_int(val: Any, default: int = 0) -> int:
    if val is None or val == "":
        return default
    ival = int(val)
    if ival < 0:
        raise ValueError("Count fields cannot be negative.")
    return ival


def _parse_dim(val: Any, name: str) -> float | None:
    if val is None or val == "":
        return None
    fval = float(val)
    if fval <= 0:
        raise ValueError(f"Dimension '{name}' must be positive.")
    return fval


def build_ui_features(payload: dict[str, Any]) -> pd.DataFrame:
    """Convert simple UI selections into the 28 columns expected by CatBoost_d8_i900."""
    category_id = payload.get("category")
    if not category_id or category_id not in UI_CATEGORY_NAMES:
        raise ValueError(f"Invalid or missing 'category': {category_id}")

    subcategory = (payload.get("subcategory") or "").strip() or None
    furniture_type = (payload.get("furniture_type") or "").strip() or "Same"
    material = (payload.get("material") or "").strip() or "Other"
    secondary_material = (payload.get("secondary_material") or "").strip() or "None"
    upholstery = (payload.get("upholstery_material") or "").strip().lower() or "none"
    finish_type = (payload.get("finish_type") or "").strip().lower() or "standard"
    color = (payload.get("color") or "").strip() or "Unknown"
    product_range = (payload.get("product_range") or "").strip() or "Unknown"
    bed_size = (payload.get("bed_size") or "none").strip().lower() or "none"
    firmness = (payload.get("mattress_firmness") or "none").strip().lower() or "none"
    configuration = (payload.get("configuration") or "standard").strip().lower() or "standard"

    width = _parse_dim(payload.get("width"), "width")
    depth = _parse_dim(payload.get("depth"), "depth")
    height = _parse_dim(payload.get("height"), "height")
    dims = [d for d in (width, depth, height) if d is not None]

    if dims:
        dim_max = max(dims)
        dim_min = min(dims)
        dim_product = float(np.prod(dims[:3]))
        n_dims = len(dims)
    else:
        dim_max = np.nan
        dim_min = np.nan
        dim_product = np.nan
        n_dims = 0

    n_seats = _parse_pos_int(payload.get("n_seats"), 0)
    n_pieces = _parse_pos_int(payload.get("n_pieces"), 1) or 1
    n_doors = _parse_pos_int(payload.get("n_doors"), 0)
    n_drawers = _parse_pos_int(payload.get("n_drawers"), 0)
    n_shelves = _parse_pos_int(payload.get("n_shelves"), 0)
    has_storage = 1 if (bool(payload.get("has_storage", False)) or n_drawers > 0 or "storage" in configuration) else 0
    is_combo = 1 if (bool(payload.get("is_combo", False)) or n_pieces > 1 or "set" in furniture_type.lower()) else 0

    top_cat, sub_cat, cat_depth, lvl5 = _resolve_hierarchy(category_id, subcategory, furniture_type)

    row = {
        "dim_max": dim_max,
        "dim_min": dim_min,
        "dim_product": dim_product,
        "n_dims": n_dims,
        "is_combo": is_combo,
        "category_depth": cat_depth,
        "width": width if width is not None else np.nan,
        "depth": depth if depth is not None else np.nan,
        "height": height if height is not None else np.nan,
        "n_seats": n_seats,
        "n_pieces": n_pieces,
        "n_doors": n_doors,
        "n_drawers": n_drawers,
        "n_shelves": n_shelves,
        "has_storage": has_storage,
        "top_category": top_cat,
        "sub_category": sub_cat,
        "furniture_type": furniture_type,
        "product_range": product_range,
        "bed_size": bed_size,
        "primary_material": material,
        "color_spec": color,
        "cat_level_5": lvl5,
        "secondary_material": secondary_material,
        "upholstery_material": upholstery,
        "finish_type": finish_type,
        "mattress_firmness": firmness,
        "configuration": configuration,
    }
    return pd.DataFrame([row], columns=UI_FEATURE_COLUMNS)


def predict_furniture_price(payload: dict[str, Any]) -> dict[str, Any]:
    """Predict furniture price in EGP from UI selections, preventing negative prices."""
    model = load_price_model()
    features_df = build_ui_features(payload)
    raw_pred = float(model.predict(features_df)[0])
    predicted_egp = round(max(0.0, raw_pred), 2)

    return {
        "predicted_price_egp": predicted_egp,
        "currency": "EGP",
        "price_note": "Estimated from IKEA US 2025 catalog prices converted to EGP (1 USD = 54.50 EGP).",
    }
