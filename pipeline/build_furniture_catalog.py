"""Rebuild data/processed/furniture_catalog.parquet from ikea_us_cleaned.parquet
preserving all 30,418 products, images, full details, and deterministic product grouping.
"""

from __future__ import annotations

import os
import sys

import pandas as pd

_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _ROOT_DIR not in sys.path:
    sys.path.insert(0, _ROOT_DIR)

from backend.core.config import DATA_IKEA_DIR
from backend.features.furniture.grouping import enrich_catalog_grouping

USD_TO_EGP = 54.50
CLEANED_PATH = os.path.join(DATA_IKEA_DIR, "cleaned", "ikea_us_cleaned.parquet")
CATALOG_PATH = os.path.join(DATA_IKEA_DIR, "processed", "furniture_catalog.parquet")


def build_furniture_catalog(
    cleaned_path: str = CLEANED_PATH,
    output_path: str = CATALOG_PATH,
    usd_to_egp: float = USD_TO_EGP,
) -> pd.DataFrame:
    """Build enriched catalog Parquet across the entire cleaned IKEA dataset."""
    df = pd.read_parquet(cleaned_path).copy()
    df["product_id"] = df["product_id"].astype(str)
    df["currency"] = "EGP"
    df["price_egp"] = (df["price"].astype(float) * usd_to_egp).round(2)

    df = enrich_catalog_grouping(df)

    catalog_cols = [
        "product_id",
        "product_group_id",
        "product_base_name",
        "variant_label",
        "variant_count",
        "clean_title",
        "product_range",
        "top_category",
        "sub_category",
        "leaf_category",
        "category_depth",
        "category_path",
        "category_tree",
        "materials_text",
        "good_to_know_text",
        "care_text",
        "description",
        "price",
        "currency",
        "price_egp",
        "source_url",
        "primary_image",
        "image_urls",
    ]
    out_df = df[catalog_cols].copy()
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    out_df.to_parquet(output_path, index=False)
    return out_df


if __name__ == "__main__":
    result = build_furniture_catalog()
    print(
        f"Saved {len(result):,} rows across {result['product_group_id'].nunique():,} "
        f"unique product groups to {CATALOG_PATH}"
    )
