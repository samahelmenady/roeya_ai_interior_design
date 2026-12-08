"""Deterministic product-group and variant identification across the entire IKEA dataset."""

from __future__ import annotations

import hashlib
import re
import unicodedata
from typing import Iterable

import pandas as pd


def extract_product_base_name(clean_title: str) -> str:
    """Extract the canonical product name before the first comma (stripped)."""
    text = str(clean_title or "").strip()
    if not text:
        return "Unnamed Product"
    return text.split(",", 1)[0].strip()


def extract_variant_label(clean_title: str) -> str:
    """Extract the variant portion (color/finish/size) after the first comma."""
    text = str(clean_title or "").strip()
    if "," not in text:
        return "Standard"
    rest = text.split(",", 1)[1].strip()
    return rest or "Standard"


def _normalize_group_key(base_name: str) -> str:
    s = str(base_name or "").strip().lower()
    s = re.sub(r"\s*[/&]+\s*", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def make_product_group_id(base_name: str) -> str:
    """Build a collision-free, URL-safe deterministic group ID for a base product name."""
    norm = _normalize_group_key(base_name)
    ascii_slug = unicodedata.normalize("NFKD", norm).encode("ascii", "ignore").decode("ascii")
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_slug).strip("-")[:64].strip("-") or "product"
    digest = hashlib.sha1(norm.encode("utf-8")).hexdigest()[:6]
    return f"{slug}-{digest}"


def enrich_catalog_grouping(df: pd.DataFrame) -> pd.DataFrame:
    """Attach `product_base_name`, `product_group_id`, `variant_label`, and `variant_count`."""
    out = df.copy()
    out["product_base_name"] = out["clean_title"].apply(extract_product_base_name)
    out["product_group_id"] = out["product_base_name"].apply(make_product_group_id)
    out["variant_label"] = out["clean_title"].apply(extract_variant_label)
    counts = out["product_group_id"].value_counts()
    out["variant_count"] = out["product_group_id"].map(counts).astype(int)
    return out


def deduplicate_image_list(urls: Iterable[str]) -> list[str]:
    """Preserve order while removing empty or duplicate image paths."""
    seen: set[str] = set()
    cleaned: list[str] = []
    for u in urls:
        s = str(u or "").strip()
        if s and s not in seen:
            seen.add(s)
            cleaned.append(s)
    return cleaned
