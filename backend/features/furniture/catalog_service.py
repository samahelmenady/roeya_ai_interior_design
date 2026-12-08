"""Catalog and dynamic filter service for IKEA US 2025 furniture data."""

from __future__ import annotations

import os
import re
from functools import lru_cache
from typing import Any

import numpy as np
import pandas as pd

from backend.core.config import DATA_IKEA_DIR
from backend.features.furniture.grouping import (
    deduplicate_image_list,
    enrich_catalog_grouping,
)

CATALOG_PATH = os.path.join(DATA_IKEA_DIR, "processed", "furniture_catalog.parquet")
CLEANED_PATH = os.path.join(DATA_IKEA_DIR, "cleaned", "ikea_us_cleaned.parquet")
IMAGES_ROOT = os.path.join(DATA_IKEA_DIR, "images")

UI_CATEGORIES: list[dict[str, str]] = [
    {"id": "sofas_armchairs", "name": "Sofas & Armchairs"},
    {"id": "beds_mattresses", "name": "Beds & Mattresses"},
    {"id": "tables_chairs", "name": "Tables & Chairs"},
    {"id": "storage_organization", "name": "Storage & Organization"},
    {"id": "office_furniture", "name": "Office Furniture"},
    {"id": "kitchen_furniture", "name": "Kitchen Furniture"},
    {"id": "bathroom_furniture", "name": "Bathroom Furniture"},
    {"id": "outdoor_furniture", "name": "Outdoor Furniture"},
    {"id": "kids_furniture", "name": "Kids Furniture"},
    {"id": "lighting", "name": "Lighting"},
    {"id": "rugs_textiles", "name": "Rugs & Textiles"},
    {"id": "home_decor", "name": "Home Decor"},
]

UI_CATEGORY_NAMES = {c["id"]: c["name"] for c in UI_CATEGORIES}

# Category-specific dynamic fields shown in UI (keeps UX clean & relevant)
CATEGORY_RELEVANT_FIELDS: dict[str, list[str]] = {
    "sofas_armchairs": ["furniture_type", "n_seats", "upholstery_material", "configuration", "color", "dimensions", "product_range"],
    "beds_mattresses": ["furniture_type", "bed_size", "material", "mattress_firmness", "has_storage", "color", "dimensions", "product_range"],
    "tables_chairs": ["furniture_type", "material", "finish_type", "n_seats", "n_pieces", "configuration", "color", "dimensions", "product_range"],
    "storage_organization": ["furniture_type", "material", "finish_type", "n_doors", "n_drawers", "n_shelves", "color", "dimensions", "product_range"],
    "office_furniture": ["furniture_type", "material", "n_drawers", "has_storage", "color", "dimensions", "product_range"],
    "kitchen_furniture": ["furniture_type", "material", "finish_type", "n_doors", "n_drawers", "color", "dimensions", "product_range"],
    "bathroom_furniture": ["furniture_type", "material", "finish_type", "n_doors", "n_drawers", "configuration", "color", "dimensions", "product_range"],
    "outdoor_furniture": ["furniture_type", "material", "n_seats", "configuration", "color", "dimensions", "product_range"],
    "kids_furniture": ["furniture_type", "material", "bed_size", "has_storage", "color", "dimensions", "product_range"],
    "lighting": ["furniture_type", "material", "finish_type", "color", "dimensions", "product_range"],
    "rugs_textiles": ["furniture_type", "material", "bed_size", "n_pieces", "color", "dimensions", "product_range"],
    "home_decor": ["furniture_type", "material", "n_pieces", "color", "dimensions", "product_range"],
}

EXCLUDED_SUBCATEGORIES = {
    "Sofa & armchairs covers",
    "Sofa legs",
    "Sofa & armchair cushions & headrests",
    "Bed frame covers",
    "Bed legs",
    "Bed slats",
    "Underbed storage bags & bins",
    "Appliances",
    "Kitchen faucets & sinks",
    "Kitchen drawer organization",
    "Bathroom accessories & organizers",
    "Bathroom faucets & sink taps",
    "Bathroom countertop & drawer organizers",
    "Showers",
    "LED light bulbs",
    "Outdoor patio accessories",
    "Outdoor tiles & flooring",
    "Fabric & sewing accessories",
    "Wrapping paper and bags",
    "Home fragrance",
}

MATERIAL_KEYWORDS = [
    "Solid pine",
    "Solid acacia",
    "Solid oak",
    "Solid birch",
    "Solid wood",
    "Wood veneer",
    "Particleboard",
    "Fiberboard",
    "Steel",
    "Aluminum",
    "Polyester",
    "Cotton",
    "Wool",
    "Leather",
    "Rattan",
    "Glass",
    "Polypropylene",
    "Plastic",
    "Bamboo",
    "Stoneware",
]

UNICODE_FRACS = {
    "½": ".5", "¼": ".25", "¾": ".75",
    "⅛": ".125", "⅜": ".375", "⅝": ".625", "⅞": ".875",
    "⅓": ".333", "⅔": ".667",
}


def _map_ui_category(row: pd.Series) -> str | None:
    tc = row["top_category"]
    sc = row["sub_category"]
    if sc in EXCLUDED_SUBCATEGORIES:
        return None

    if tc == "Sofas & armchairs":
        return "sofas_armchairs"
    if tc == "Beds & mattresses":
        return "beds_mattresses"
    if tc == "Tables & chairs":
        return "tables_chairs"
    if tc in ("Storage & organization", "Storage containers, organizers & baskets"):
        return "storage_organization"
    if tc == "Desk & desk chairs":
        return "office_furniture"
    if tc == "Kitchen, appliances & supplies":
        return "kitchen_furniture"
    if tc == "Bathroom: furniture, supplies & more":
        return "bathroom_furniture"
    if tc == "Outdoor":
        return "outdoor_furniture"
    if tc == "Baby & kids":
        return "kids_furniture"
    if tc == "Lighting":
        return "lighting"
    if tc in ("Flooring, rugs & mats", "Home textiles"):
        return "rugs_textiles"
    if tc in ("Home decor & accessories", "Plants & planters"):
        return "home_decor"
    if tc == "Other":
        rng = str(row["clean_title"]).split()[0].upper()
        if rng in ("BESTÅ", "BILLY", "LÅDMAKARE", "SAMLA"):
            return "storage_organization"
        if rng == "FINNALA":
            return "sofas_armchairs"
        if rng in ("SKYDRAG", "SILVERGLANS"):
            return "lighting"
        if rng == "SEKTION":
            return "kitchen_furniture"
        if rng == "HÖSTAGILLE":
            return "home_decor"
    return None


def _extract_color_spec(title: str) -> str | None:
    parts = [p.strip() for p in str(title).split(",")]
    if len(parts) < 2:
        return None
    cand = parts[1]
    if re.match(r'^[\d\s/."x-]+$', cand.lower()) or len(cand) > 40:
        return None
    return cand


def _extract_two_materials(materials_text: str) -> tuple[str, str]:
    lower = str(materials_text).lower()
    found = [kw for kw in MATERIAL_KEYWORDS if kw.lower() in lower]
    m1 = found[0] if len(found) > 0 else "Other"
    m2 = found[1] if len(found) > 1 else "None"
    return m1, m2


def _extract_primary_material(materials_text: str) -> str:
    return _extract_two_materials(materials_text)[0]


def _extract_upholstery(text: str) -> str:
    t = str(text).lower()
    for u in ("leather", "velvet", "boucle", "chenille", "rattan", "linen", "cotton", "polyester"):
        if u in t:
            return u
    return "none"


def _extract_finish(title: str) -> str:
    t = str(title).lower()
    for f in (
        "high-gloss", "matte", "oak effect", "walnut effect", "birch effect",
        "stained", "veneer", "lacquer", "galvanized", "stainless steel",
    ):
        if f in t:
            return f
    return "standard"


def _normalize_dim_text(text: str) -> str:
    s = str(text)
    for k, v in UNICODE_FRACS.items():
        s = re.sub(rf"(\d)\s*{k}", rf"\1{v}", s)
        s = s.replace(k, f"0{v}")
    s = re.sub(r"(\d+)\s+(\d+)/(\d+)", lambda m: f"{int(m.group(1)) + int(m.group(2))/int(m.group(3)):.3f}", s)
    return s


def _extract_dims_detailed(title: str) -> tuple[float | None, float | None, float | None, float | None, float | None, str]:
    m_str = re.search(r'([\d\s./½¼¾⅛⅜⅝⅞]+"(?:\s*x\s*[\d\s./½¼¾⅛⅜⅝⅞]+")*)', str(title))
    dim_label = m_str.group(1).strip() if m_str else ""
    norm = _normalize_dim_text(str(title).lower())
    vals = [float(x) for x in re.findall(r'(\d+(?:\.\d+)?)\s*(?=x|")', norm) if 0 < float(x) <= 500]
    if not vals:
        vals = [float(x) * 12.0 for x in re.findall(r"(\d+(?:\.\d+)?)\s*'", norm) if 0 < float(x) * 12.0 <= 500]
    if not vals:
        vals = [float(x) / 2.54 for x in re.findall(r"(\d+(?:\.\d+)?)\s*cm\b", norm) if 0 < float(x) / 2.54 <= 500]
    if not vals:
        return None, None, None, None, None, dim_label
    w = vals[0]
    d = vals[1] if len(vals) > 1 else None
    h = vals[2] if len(vals) > 2 else None
    return w, d, h, min(vals), max(vals), dim_label


def _extract_count(text: str, pattern: str, default: int = 0, cap: int = 20) -> int:
    m = re.search(pattern, str(text).lower())
    if m:
        return min(int(m.group(1)), cap)
    return default


def _extract_pieces(t: str) -> int:
    m = re.search(r"set of\s*(\d+)|(\d+)-pack|(\d+)\s*pieces", str(t).lower())
    if m:
        for g in m.groups():
            if g:
                return min(int(g), 24)
    return 1


def _detect_bed_size(title: str) -> str:
    t = str(title).lower()
    for sz in ("king", "queen", "full", "twin", "crib"):
        if re.search(rf"\b{sz}\b", t):
            return sz
    return "none"


def _detect_firmness(title: str) -> str:
    t = str(title).lower()
    for f in ("medium firm", "extra firm", "firm", "plush", "soft"):
        if f in t:
            return f
    return "none"


def _detect_config(title: str) -> str:
    t = str(title).lower()
    configs = [
        kw for kw in (
            "corner", "sectional", "chaise", "modular", "sleeper",
            "extendable", "with storage", "wall-mounted", "glass door",
            "with mirror", "with sink", "with mattress", "headrest",
        )
        if kw in t
    ]
    return ", ".join(configs[:3]) if configs else "standard"


def resolve_image_url(primary_image: str) -> str:
    """Return local Flask-served image path if file exists, else empty string."""
    rel = str(primary_image or "").lstrip("/")
    if not rel:
        return ""
    full_path = os.path.join(IMAGES_ROOT, rel)
    if os.path.exists(full_path):
        return f"/furniture/images/{rel}"
    return ""


def _build_dimensions_display(row: pd.Series) -> str:
    dims_str = str(row.get("dimensions_str") or "").strip()
    if dims_str:
        return dims_str
    bed_sz = str(row.get("bed_size") or "none").strip()
    if bed_sz != "none":
        return bed_sz.title()
    return "Standard"


def _build_specs_summary(row: pd.Series, dims_display: str) -> str:
    parts = [str(row["primary_material"])]
    if row.get("color_spec"):
        parts.append(str(row["color_spec"]))
    if dims_display != "Standard":
        parts.append(dims_display)
    if int(row.get("n_seats") or 0) > 0:
        parts.append(f"{int(row['n_seats'])}-seat")
    return " · ".join(parts)


@lru_cache(maxsize=1)
def load_full_catalog() -> pd.DataFrame:
    """Load and enrich the entire cleaned IKEA US 2025 dataset (all 30,418 products)."""
    if not os.path.exists(CATALOG_PATH):
        raise FileNotFoundError(f"Catalog file not found: {CATALOG_PATH}")

    df = pd.read_parquet(CATALOG_PATH).copy()
    df["product_id"] = df["product_id"].astype(str)

    if os.path.exists(CLEANED_PATH):
        clean_cols = ["product_id", "category_tree", "category_depth", "category_path", "good_to_know_text", "care_text"]
        missing_in_cat = [c for c in clean_cols if c != "product_id" and c not in df.columns]
        if missing_in_cat:
            clean_extra = pd.read_parquet(CLEANED_PATH, columns=["product_id"] + missing_in_cat)
            clean_extra["product_id"] = clean_extra["product_id"].astype(str)
            df = df.merge(clean_extra, on="product_id", how="left")

    if "category_tree" in df.columns:
        df["furniture_type"] = df["category_tree"].apply(
            lambda t: str(t[3]) if hasattr(t, "__len__") and len(t) > 3 else None
        )
        df["cat_level_5"] = df["category_tree"].apply(
            lambda t: str(t[4]) if hasattr(t, "__len__") and len(t) > 4 else "Same"
        )
        df["furniture_type"] = df["furniture_type"].fillna("Same").astype(str)
        df["cat_level_5"] = df["cat_level_5"].fillna("Same").astype(str)
        df["category_depth"] = df["category_depth"].fillna(6).astype(int)
    else:
        df["furniture_type"] = df["sub_category"].astype(str)
        df["cat_level_5"] = "Same"
        df["category_depth"] = 6

    for text_col in ("good_to_know_text", "care_text", "category_path", "description", "materials_text"):
        if text_col not in df.columns:
            df[text_col] = ""
        df[text_col] = df[text_col].fillna("").astype(str)

    if "product_group_id" not in df.columns or "product_base_name" not in df.columns or "variant_label" not in df.columns:
        df = enrich_catalog_grouping(df)
    else:
        df["product_group_id"] = df["product_group_id"].astype(str)
        df["product_base_name"] = df["product_base_name"].astype(str)
        df["variant_label"] = df["variant_label"].astype(str)
        if "variant_count" not in df.columns:
            counts = df["product_group_id"].value_counts()
            df["variant_count"] = df["product_group_id"].map(counts).astype(int)

    df["ui_category_id"] = df.apply(_map_ui_category, axis=1)
    df["ui_category_name"] = df["ui_category_id"].map(UI_CATEGORY_NAMES).fillna("")
    if "product_range" not in df.columns:
        df["product_range"] = df["clean_title"].apply(
            lambda t: str(t).split()[0] if isinstance(t, str) and t.split() else "UNKNOWN"
        )
    df["color_spec"] = df["clean_title"].apply(_extract_color_spec)
    mats_2 = df["materials_text"].apply(_extract_two_materials)
    df["primary_material"] = [m[0] for m in mats_2]
    df["secondary_material"] = [m[1] for m in mats_2]
    df["upholstery_material"] = (df["clean_title"] + " " + df["materials_text"]).apply(_extract_upholstery)
    df["finish_type"] = df["clean_title"].apply(_extract_finish)

    dims = df["clean_title"].apply(_extract_dims_detailed)
    df["width"] = [d[0] for d in dims]
    df["depth"] = [d[1] for d in dims]
    df["height"] = [d[2] for d in dims]
    df["dim_min"] = [d[3] for d in dims]
    df["dim_max"] = [d[4] for d in dims]
    df["dimensions_str"] = [d[5] for d in dims]

    combined_text = df["clean_title"] + " " + df["description"]
    df["n_seats"] = df["clean_title"].apply(
        lambda t: _extract_count(t, r"(\d+)-seat", 0, 12) or (2 if "loveseat" in str(t).lower() else 0)
    )
    df["n_pieces"] = df["clean_title"].apply(_extract_pieces)
    df["n_doors"] = combined_text.apply(lambda t: _extract_count(t, r"(\d+)[- ]doors?", 0, 12))
    df["n_drawers"] = combined_text.apply(lambda t: _extract_count(t, r"(\d+)[- ]drawers?", 0, 16))
    df["n_shelves"] = combined_text.apply(lambda t: _extract_count(t, r"(\d+)[- ]shel(?:f|ves)", 0, 20))
    df["bed_size"] = df["clean_title"].apply(_detect_bed_size)
    df["mattress_firmness"] = df["clean_title"].apply(_detect_firmness)
    df["has_storage"] = combined_text.str.contains(r"storage|drawer|underbed", case=False, regex=True).astype(int)
    df["configuration"] = df["clean_title"].apply(_detect_config)

    return df.reset_index(drop=True)


@lru_cache(maxsize=1)
def load_furniture_catalog() -> pd.DataFrame:
    """Load and index the UI-mapped IKEA US 2025 furniture catalog once."""
    full = load_full_catalog()
    return full[full["ui_category_id"].notna()].reset_index(drop=True)


def get_product_details(identifier: str) -> dict[str, Any]:
    """Return full details, all variants, and all gallery images strictly for one product group."""
    ident = str(identifier or "").strip()
    if not ident:
        raise ValueError("Product identifier is required.")

    full_df = load_full_catalog()
    matched = full_df[full_df["product_id"] == ident]
    selected_product_id: str | None = None
    if not matched.empty:
        selected_product_id = str(matched.iloc[0]["product_id"])
        group_id = str(matched.iloc[0]["product_group_id"])
    else:
        matched_group = full_df[full_df["product_group_id"] == ident]
        if matched_group.empty:
            raise KeyError(f"Product '{ident}' not found.")
        group_id = ident
        selected_product_id = str(matched_group.iloc[0]["product_id"])

    group_df = full_df[full_df["product_group_id"] == group_id].drop_duplicates(subset=["product_id"]).copy()
    group_df = group_df.sort_values(
        by=["price_egp", "variant_label", "product_id"],
        ascending=[True, True, True],
    )

    variants: list[dict[str, Any]] = []
    gallery_images: list[dict[str, Any]] = []
    seen_gallery_urls: set[str] = set()

    for _, row in group_df.iterrows():
        pid = str(row["product_id"])
        dims_display = _build_dimensions_display(row)
        specs_summary = _build_specs_summary(row, dims_display)

        raw_imgs = list(row["image_urls"]) if hasattr(row.get("image_urls"), "__len__") and not isinstance(row.get("image_urls"), str) else []
        if row.get("primary_image"):
            raw_imgs = [row["primary_image"]] + raw_imgs
        resolved_imgs = [resolve_image_url(p) for p in deduplicate_image_list(raw_imgs)]
        resolved_imgs = [u for u in resolved_imgs if u]
        primary_url = resolved_imgs[0] if resolved_imgs else ""

        color_val = str(row["color_spec"]) if row.get("color_spec") else ""
        variant_label = str(row.get("variant_label") or color_val or "Standard")

        variant_item = {
            "product_id": pid,
            "product_group_id": group_id,
            "name": str(row["clean_title"]),
            "product_base_name": str(row["product_base_name"]),
            "variant_label": variant_label,
            "color": color_val,
            "dimensions": dims_display,
            "material": str(row["primary_material"]),
            "secondary_material": str(row["secondary_material"]),
            "upholstery_material": str(row["upholstery_material"]),
            "finish_type": str(row["finish_type"]),
            "bed_size": str(row["bed_size"]),
            "mattress_firmness": str(row["mattress_firmness"]),
            "configuration": str(row["configuration"]),
            "n_seats": int(row["n_seats"]),
            "n_doors": int(row["n_doors"]),
            "n_drawers": int(row["n_drawers"]),
            "n_shelves": int(row["n_shelves"]),
            "n_pieces": int(row["n_pieces"]),
            "has_storage": bool(int(row["has_storage"])),
            "price_egp": round(float(row["price_egp"]), 2),
            "price_usd": round(float(row["price"]), 2),
            "image_url": primary_url,
            "images": resolved_imgs,
            "product_url": str(row["source_url"]),
            "description": str(row["description"]),
            "materials_text": str(row["materials_text"]),
            "good_to_know": str(row["good_to_know_text"]),
            "care_instructions": str(row["care_text"]),
            "top_category": str(row["top_category"]),
            "category": str(row["sub_category"]),
            "leaf_category": str(row["leaf_category"]),
            "furniture_type": str(row["furniture_type"]),
            "ui_category_id": str(row["ui_category_id"] or ""),
            "ui_category_name": str(row["ui_category_name"] or ""),
            "category_path": str(row["category_path"]),
            "product_range": str(row["product_range"]),
            "specifications": specs_summary,
        }
        variants.append(variant_item)

        for img_url in resolved_imgs:
            if img_url not in seen_gallery_urls:
                seen_gallery_urls.add(img_url)
                gallery_images.append({
                    "image_url": img_url,
                    "variant_product_id": pid,
                    "variant_label": variant_label,
                    "color": color_val,
                    "price_egp": variant_item["price_egp"],
                })

    selected = next((v for v in variants if v["product_id"] == selected_product_id), variants[0])

    return {
        "product_group_id": group_id,
        "selected_product_id": selected["product_id"],
        "product_base_name": selected["product_base_name"],
        "variant_count": len(variants),
        "selected_variant": selected,
        "variants": variants,
        "images": gallery_images,
    }


def get_categories() -> list[dict[str, Any]]:
    """Return the 12 UI main categories with product counts and a representative image URL."""
    df = load_furniture_catalog()
    counts = df["ui_category_id"].value_counts().to_dict()
    images_root = os.path.join(DATA_IKEA_DIR, "images")
    result: list[dict[str, Any]] = []
    for cat in UI_CATEGORIES:
        cat_id = cat["id"]
        image_url = ""
        sub_imgs = df.loc[df["ui_category_id"] == cat_id, "primary_image"].dropna().head(10)
        for rel in sub_imgs:
            rel_clean = str(rel).lstrip("/")
            if rel_clean and os.path.isfile(os.path.join(images_root, rel_clean)):
                image_url = f"/furniture/images/{rel_clean}"
                break
        result.append({
            "id": cat_id,
            "name": cat["name"],
            "product_count": int(counts.get(cat_id, 0)),
            "image_url": image_url,
        })
    return result


def get_filters(
    category_id: str,
    subcategory: str | None = None,
    furniture_type: str | None = None,
) -> dict[str, Any]:
    """Return dynamic, category-relevant filter options for a given UI category."""
    if category_id not in UI_CATEGORY_NAMES:
        raise ValueError(f"Unknown category_id: {category_id}")

    df = load_furniture_catalog()
    cat_df = df[df["ui_category_id"] == category_id]
    subcategories = sorted(cat_df["sub_category"].dropna().unique().tolist())

    filtered = cat_df
    if subcategory:
        if subcategory not in subcategories:
            raise ValueError(f"Subcategory '{subcategory}' not found in category '{category_id}'.")
        filtered = cat_df[cat_df["sub_category"] == subcategory]

    furniture_types = sorted(
        [ft for ft in filtered["furniture_type"].dropna().unique().tolist() if ft != "Same"]
    )
    if furniture_type and furniture_type in furniture_types:
        filtered = filtered[filtered["furniture_type"] == furniture_type]

    materials = (
        filtered["primary_material"]
        .value_counts()
        .loc[lambda s: s.index != "Other"]
        .head(15)
        .index.tolist()
    )
    upholstery_materials = [
        u for u in filtered["upholstery_material"].value_counts().index.tolist() if u != "none"
    ]
    finish_types = [
        f for f in filtered["finish_type"].value_counts().index.tolist() if f != "standard"
    ]
    colors = filtered["color_spec"].dropna().value_counts().head(20).index.tolist()
    ranges = filtered["product_range"].value_counts().head(25).index.tolist()
    configurations = [
        c for c in filtered["configuration"].value_counts().head(12).index.tolist() if c != "standard"
    ]
    bed_sizes = [
        b for b in ("twin", "full", "queen", "king", "crib")
        if (filtered["bed_size"] == b).any()
    ]
    mattress_firmnesses = [
        f for f in ("soft", "plush", "medium firm", "firm", "extra firm")
        if (filtered["mattress_firmness"] == f).any()
    ]

    n_seats_opts = sorted([int(v) for v in filtered["n_seats"].unique() if v > 0])
    n_doors_opts = sorted([int(v) for v in filtered["n_doors"].unique() if v > 0])
    n_drawers_opts = sorted([int(v) for v in filtered["n_drawers"].unique() if v > 0])
    n_shelves_opts = sorted([int(v) for v in filtered["n_shelves"].unique() if v > 0])
    n_pieces_opts = sorted([int(v) for v in filtered["n_pieces"].unique() if v > 1])

    dim_min_vals = filtered["dim_min"].dropna()
    dim_max_vals = filtered["dim_max"].dropna()
    dim_range = (
        {
            "min": round(float(dim_min_vals.min()), 1),
            "max": round(float(dim_max_vals.max()), 1),
        }
        if not dim_min_vals.empty and not dim_max_vals.empty
        else None
    )

    return {
        "category": category_id,
        "category_name": UI_CATEGORY_NAMES[category_id],
        "subcategory": subcategory,
        "furniture_type": furniture_type,
        "relevant_fields": CATEGORY_RELEVANT_FIELDS.get(category_id, ["furniture_type", "material", "color", "dimensions"]),
        "product_count": int(len(filtered)),
        "subcategories": subcategories,
        "furniture_types": furniture_types,
        "materials": materials,
        "upholstery_materials": upholstery_materials,
        "finish_types": finish_types,
        "colors": colors,
        "product_ranges": ranges,
        "configurations": configurations,
        "bed_sizes": bed_sizes,
        "mattress_firmnesses": mattress_firmnesses,
        "n_seats_options": n_seats_opts,
        "n_doors_options": n_doors_opts,
        "n_drawers_options": n_drawers_opts,
        "n_shelves_options": n_shelves_opts,
        "n_pieces_options": n_pieces_opts,
        "has_storage_available": bool((filtered["has_storage"] == 1).any()),
        "dimension_range": dim_range,
    }


def get_catalog_subset(category_id: str | None = None, subcategory: str | None = None) -> pd.DataFrame:
    """Return filtered catalog DataFrame for prediction defaults or recommendations."""
    df = load_furniture_catalog()
    if category_id:
        df = df[df["ui_category_id"] == category_id]
    if subcategory:
        df = df[df["sub_category"] == subcategory]
    return df
