"""Central configuration, environment resolution, and canonical class mappings."""

from __future__ import annotations

import os
import sys
from pathlib import Path
from typing import Any

import yaml

CANONICAL_CLASSES: list[str] = [
    "asian",
    "coastal",
    "contemporary",
    "craftsman",
    "eclectic",
    "farmhouse",
    "french-country",
    "industrial",
    "mediterranean",
    "mid-century-modern",
    "modern",
    "rustic",
    "scandinavian",
    "shabby-chic-style",
    "southwestern",
    "traditional",
    "transitional",
    "tropical",
    "victorian",
]

# Exact alignment between dataset folder names and frontend/index.html data-style values.
DATASET_TO_FRONTEND_STYLE: dict[str, str] = {
    "asian": "Asian",
    "coastal": "Coastal",
    "contemporary": "Contemporary",
    "craftsman": "Craftsman",
    "eclectic": "Eclectic",
    "farmhouse": "Farmhouse",
    "french-country": "French Country",
    "industrial": "Industrial",
    "mediterranean": "Mediterranean",
    "mid-century-modern": "Mid-Century Modern",
    "modern": "Modern",
    "rustic": "Rustic",
    "scandinavian": "Scandinavian",
    "shabby-chic-style": "Shabby Chic",
    "southwestern": "Southwestern",
    "traditional": "Traditional",
    "transitional": "Transitional",
    "tropical": "Tropical",
    "victorian": "Victorian",
}

FRONTEND_TO_DATASET_STYLE: dict[str, str] = {
    v.lower(): k for k, v in DATASET_TO_FRONTEND_STYLE.items()
}
FRONTEND_TO_DATASET_STYLE.update({k.lower(): k for k in CANONICAL_CLASSES})
FRONTEND_TO_DATASET_STYLE["shabby chic style"] = "shabby-chic-style"
FRONTEND_TO_DATASET_STYLE["mid century modern"] = "mid-century-modern"
FRONTEND_TO_DATASET_STYLE["french country"] = "french-country"

# Domain notes for visually overlapping interior style clusters.
STYLE_DISAMBIGUATION_NOTES: dict[str, str] = {
    "modern_vs_contemporary": (
        "Modern refers to clean mid-20th-century geometric lines and warm neutrals; "
        "Contemporary reflects current fluid curves, mixed textures, and bold contrast."
    ),
    "scandinavian_vs_modern": (
        "Scandinavian emphasizes pale woods (birch/ash), hygge textiles, and bright daylight; "
        "Modern leans on sleeker industrial/lacquer surfaces and sharper minimalism."
    ),
    "transitional_vs_traditional": (
        "Transitional blends classic millwork/silhouettes with simplified neutral upholstery; "
        "Traditional retains ornate wood carvings, rich symmetry, and classic drapery."
    ),
}


def is_colab() -> bool:
    return "google.colab" in sys.modules


def resolve_project_root(start_path: str | Path | None = None) -> Path:
    cwd = Path(start_path).resolve() if start_path else Path.cwd().resolve()
    for candidate in (cwd, cwd.parent, cwd.parent.parent):
        if (candidate / "backend").is_dir() and (candidate / "notebooks").is_dir():
            return candidate
    return cwd


def resolve_drive_root(project_root: Path | None = None) -> Path:
    if is_colab():
        return Path("/content/drive/MyDrive/Roeya")
    return project_root or resolve_project_root()


def resolve_secret(key: str, default: str = "") -> str:
    """Resolve an API secret from env vars or Colab userdata without hardcoding."""
    val = os.getenv(key, "").strip()
    if val:
        return val
    if is_colab():
        try:
            from google.colab import userdata

            val = (userdata.get(key) or "").strip()
            if val:
                return val
        except Exception:
            pass
    return default


def load_training_config(config_path: str | Path | None = None) -> dict[str, Any]:
    root = resolve_project_root()
    path = Path(config_path) if config_path else root / "configs" / "training_config.yaml"
    if not path.exists():
        raise FileNotFoundError(f"Training config not found: {path}")
    with open(path, encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def map_dataset_style_to_frontend(dataset_style: str) -> str:
    key = (dataset_style or "").strip().lower()
    return DATASET_TO_FRONTEND_STYLE.get(key, dataset_style.replace("-", " ").title())


def map_frontend_style_to_dataset(frontend_style: str) -> str | None:
    key = (frontend_style or "").strip().lower()
    return FRONTEND_TO_DATASET_STYLE.get(key)
