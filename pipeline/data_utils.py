"""Dataset validation, leak-free cleaning, multi-band LSH pHash grouping, and cache integrity."""

from __future__ import annotations

import hashlib
import json
import shutil
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any

import pandas as pd
from PIL import Image, ImageOps
from sklearn.model_selection import StratifiedGroupKFold

from .config import CANONICAL_CLASSES

IMAGE_EXTS = {".jpg", ".jpeg", ".png", ".webp", ".bmp"}


def is_valid_clean_dir(path: Path) -> bool:
    if not (path.exists() and (path / "train").is_dir() and (path / "val").is_dir() and (path / "test").is_dir()):
        return False
    train_classes = [d.name for d in (path / "train").iterdir() if d.is_dir()]
    return len(train_classes) == len(CANONICAL_CLASSES)


def compute_image_hashes(filepath: Path, phash_size: int = 16) -> dict[str, Any]:
    """Decode image safely (EXIF-normalized RGB) and compute MD5, pixel SHA-256, and 256-bit pHash."""
    import imagehash

    info: dict[str, Any] = {
        "md5": None,
        "pixel_hash": None,
        "phash": None,
        "width": None,
        "height": None,
        "error": None,
    }
    try:
        h = hashlib.md5()
        with open(filepath, "rb") as fh:
            for chunk in iter(lambda: fh.read(65536), b""):
                h.update(chunk)
        info["md5"] = h.hexdigest()

        with Image.open(filepath) as im:
            im.load()
            rgb = ImageOps.exif_transpose(im).convert("RGB")
            info["width"], info["height"] = rgb.size
            info["pixel_hash"] = hashlib.sha256(
                f"{rgb.width}x{rgb.height}:".encode("utf-8") + rgb.tobytes()
            ).hexdigest()
            info["phash"] = imagehash.phash(rgb, hash_size=phash_size)
    except Exception as exc:
        info["error"] = str(exc)
    return info


def _find_split_dir(root: Path, split_keyword: str) -> Path | None:
    for candidate in (root / split_keyword / split_keyword, root / split_keyword):
        if candidate.is_dir():
            subdirs = [d for d in candidate.iterdir() if d.is_dir()]
            if len(subdirs) >= 2:
                return candidate
    return None


def _group_near_duplicates(records: list[dict[str, Any]], threshold: int = 10) -> list[str]:
    """
    Cluster near-duplicate images via 16-band LSH over 256-bit pHash (64 hex chars).
    By the pigeonhole principle, any pair with Hamming distance <= 10 shares at least
    6 identical 4-hex (16-bit) bands, guaranteeing 100% recall in ~O(N) time.
    """
    n = len(records)
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    band_buckets: dict[tuple[int, str], list[int]] = defaultdict(list)
    for idx, rec in enumerate(records):
        ph = rec["phash"]
        if ph is None:
            continue
        hex_str = str(ph)
        # Partition into 16 non-overlapping chunks (4 chars each for 64-char 256-bit pHash)
        band_len = max(2, len(hex_str) // 16)
        for b_idx in range(0, len(hex_str), band_len):
            band_buckets[(b_idx, hex_str[b_idx : b_idx + band_len])].append(idx)

    checked_pairs: set[tuple[int, int]] = set()
    for indices in band_buckets.values():
        if len(indices) < 2:
            continue
        for i in range(len(indices)):
            idx_a = indices[i]
            ph_a = records[idx_a]["phash"]
            for j in range(i + 1, len(indices)):
                idx_b = indices[j]
                if find(idx_a) == find(idx_b):
                    continue
                pair = (idx_a, idx_b) if idx_a < idx_b else (idx_b, idx_a)
                if pair in checked_pairs:
                    continue
                checked_pairs.add(pair)
                if ph_a - records[idx_b]["phash"] <= threshold:
                    union(idx_a, idx_b)

    return [f"grp_{find(i)}" for i in range(n)]


def _stratified_group_split_70_15_15(df: pd.DataFrame, seed: int = 42) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Deterministic group-aware ~70/15/15 split keeping near-duplicate groups in one split."""
    sgkf_10 = StratifiedGroupKFold(n_splits=10, shuffle=True, random_state=seed)
    folds = list(sgkf_10.split(df, df["class_name"], df["group_id"]))

    val_groups = set(df.iloc[folds[0][1]]["group_id"])
    fold1_groups = sorted(set(df.iloc[folds[1][1]]["group_id"]))
    half = len(fold1_groups) // 2
    val_groups.update(fold1_groups[:half])
    test_groups = set(df.iloc[folds[2][1]]["group_id"]) | set(fold1_groups[half:])

    def _assign(gid: str) -> str:
        if gid in val_groups:
            return "val"
        if gid in test_groups:
            return "test"
        return "train"

    assigned = df["group_id"].map(_assign)
    return df[assigned == "train"].copy(), df[assigned == "val"].copy(), df[assigned == "test"].copy()


def build_cleaned_dataset_from_raw(
    raw_root: Path,
    target_clean_dir: Path,
    seed: int = 42,
    phash_size: int = 16,
    phash_threshold: int = 10,
    dataset_version: str = "roeya-cleaned-v1",
    pipeline_schema_version: str = "2.0",
) -> Path:
    """Clean raw Kaggle interior dataset and build leak-free 70/15/15 splits."""
    train_src = _find_split_dir(raw_root, "dataset_train")
    test_src = _find_split_dir(raw_root, "dataset_test")
    if train_src is None or test_src is None:
        raise FileNotFoundError(f"Raw dataset_train/dataset_test not found inside {raw_root}")

    raw_records: list[dict[str, Any]] = []
    for orig_split, base_dir in (("train", train_src), ("test", test_src)):
        for cls_dir in sorted(base_dir.iterdir()):
            if not cls_dir.is_dir():
                continue
            for img_path in sorted(cls_dir.iterdir()):
                if img_path.is_file() and img_path.suffix.lower() in IMAGE_EXTS:
                    raw_records.append(
                        {
                            "path": img_path,
                            "filename": img_path.name,
                            "class": cls_dir.name,
                            "original_split": orig_split,
                        }
                    )

    csv_conflicts: set[str] = set()
    csv_path = raw_root / "test_labels.csv"
    if csv_path.exists():
        tdf = pd.read_csv(csv_path)
        if {"filename", "style"}.issubset(tdf.columns):
            nunique = tdf.groupby("filename")["style"].nunique()
            csv_conflicts = set(nunique[nunique > 1].index)

    pixel_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    corrupted = []
    for rec in raw_records:
        if rec["original_split"] == "test" and rec["filename"] in csv_conflicts:
            continue
        hashes = compute_image_hashes(rec["path"], phash_size=phash_size)
        if hashes["error"] is not None:
            corrupted.append({"path": str(rec["path"]), "error": hashes["error"]})
            continue
        rec.update(hashes)
        pixel_groups[rec["pixel_hash"]].append(rec)

    dedup_records: list[dict[str, Any]] = []
    conflicts = []
    same_label_removed = 0
    for _, items in pixel_groups.items():
        labels = {it["class"] for it in items}
        if len(labels) > 1:
            conflicts.extend(
                {"filename": it["filename"], "class": it["class"], "pixel_hash": it["pixel_hash"]}
                for it in items
            )
            continue
        dedup_records.append(items[0])
        same_label_removed += len(items) - 1

    group_ids = _group_near_duplicates(dedup_records, threshold=phash_threshold)
    for rec, gid in zip(dedup_records, group_ids):
        rec["group_id"] = gid
        rec["class_name"] = rec["class"]

    clean_df = pd.DataFrame(dedup_records)
    class_names = sorted(clean_df["class_name"].unique().tolist())

    train_df, val_df, test_df = _stratified_group_split_70_15_15(clean_df, seed=seed)

    if target_clean_dir.exists():
        shutil.rmtree(target_clean_dir)
    (target_clean_dir / "reports").mkdir(parents=True, exist_ok=True)

    manifest_rows = []
    for split_name, split_df in (("train", train_df), ("val", val_df), ("test", test_df)):
        for cls_name in class_names:
            (target_clean_dir / split_name / cls_name).mkdir(parents=True, exist_ok=True)
        for row in split_df.itertuples(index=False):
            dest_name = f"{row.original_split}_{row.filename}"
            dst = target_clean_dir / split_name / row.class_name / dest_name
            if dst.exists():
                dst = target_clean_dir / split_name / row.class_name / f"{row.md5[:6]}_{dest_name}"
            shutil.copy2(row.path, dst)
            manifest_rows.append(
                {
                    "filename": row.filename,
                    "class": row.class_name,
                    "original_split": row.original_split,
                    "file_md5": row.md5,
                    "pixel_hash": row.pixel_hash,
                    "group_id": row.group_id,
                    "split": split_name,
                    "dest_filename": dst.name,
                    "dest_path": str(dst),
                    "width": row.width,
                    "height": row.height,
                }
            )

    pd.DataFrame(manifest_rows).to_csv(target_clean_dir / "manifest.csv", index=False)
    if conflicts:
        pd.DataFrame(conflicts).to_csv(target_clean_dir / "reports" / "label_conflicts.csv", index=False)

    (target_clean_dir / "class_names.json").write_text(json.dumps(class_names, indent=2), encoding="utf-8")
    label2id = {c: i for i, c in enumerate(class_names)}
    id2label = {str(i): c for i, c in enumerate(class_names)}
    (target_clean_dir / "label_mappings.json").write_text(
        json.dumps({"label2id": label2id, "id2label": id2label}, indent=2), encoding="utf-8"
    )
    version_meta = {
        "pipeline_schema_version": pipeline_schema_version,
        "dataset_version": dataset_version,
        "seed": seed,
        "phash_size": phash_size,
        "phash_threshold": phash_threshold,
        "total_raw": len(raw_records),
        "total_cleaned": len(clean_df),
        "corrupted_removed": len(corrupted),
        "same_label_duplicates_removed": same_label_removed,
        "conflicting_label_records_excluded": len(conflicts),
        "split_counts": {"train": len(train_df), "val": len(val_df), "test": len(test_df)},
    }
    (target_clean_dir / "dataset_version.json").write_text(json.dumps(version_meta, indent=2), encoding="utf-8")
    return target_clean_dir


def validate_cache_integrity(
    clean_dir: Path,
    expected_dataset_version: str,
    expected_seed: int,
    expected_phash_size: int,
    expected_phash_threshold: int,
    expected_schema_version: str = "2.0",
) -> dict[str, Any]:
    """
    Strictly validate cached cleaned_data before allowing cache reuse:
    requires dataset_version.json, manifest.csv with group_id + file_md5, matching preprocessing
    config, matching disk counts, and zero cross-split group or MD5 leakage.
    """
    if not is_valid_clean_dir(clean_dir):
        return {"valid": False, "reason": "missing_split_dirs_or_19_classes"}

    ver_file = clean_dir / "dataset_version.json"
    manifest_file = clean_dir / "manifest.csv"
    if not ver_file.exists():
        return {"valid": False, "reason": "missing_dataset_version_metadata"}
    if not manifest_file.exists():
        return {"valid": False, "reason": "missing_manifest_csv"}

    ver = json.loads(ver_file.read_text(encoding="utf-8"))
    mismatches = []
    checks = {
        "pipeline_schema_version": expected_schema_version,
        "dataset_version": expected_dataset_version,
        "seed": expected_seed,
        "phash_size": expected_phash_size,
        "phash_threshold": expected_phash_threshold,
    }
    for k, expected_val in checks.items():
        if ver.get(k) != expected_val:
            mismatches.append(f"{k}: got {ver.get(k)!r}, expected {expected_val!r}")
    if mismatches:
        return {"valid": False, "reason": "config_mismatch: " + "; ".join(mismatches)}

    mdf = pd.read_csv(manifest_file)
    required_cols = {"split", "class", "file_md5", "pixel_hash", "group_id"}
    if not required_cols.issubset(mdf.columns):
        return {"valid": False, "reason": f"manifest_missing_columns: {required_cols - set(mdf.columns)}"}

    if (mdf.groupby("group_id")["split"].nunique() > 1).any():
        return {"valid": False, "reason": "near_duplicate_group_leakage_in_manifest"}
    if (mdf.groupby("file_md5")["split"].nunique() > 1).any():
        return {"valid": False, "reason": "md5_leakage_in_manifest"}
    if (mdf.groupby("pixel_hash")["split"].nunique() > 1).any():
        return {"valid": False, "reason": "pixel_hash_leakage_in_manifest"}

    disk_total = sum(
        1
        for split in ("train", "val", "test")
        for p in (clean_dir / split).rglob("*")
        if p.is_file() and p.suffix.lower() in IMAGE_EXTS
    )
    if disk_total != len(mdf):
        return {"valid": False, "reason": f"disk_manifest_count_mismatch: disk={disk_total} vs manifest={len(mdf)}"}

    return {"valid": True, "reason": "ok", "version": ver, "total_images": disk_total}


def invalidate_cache_dir(path: Path) -> None:
    if path.exists():
        if path.is_dir():
            shutil.rmtree(path)
        else:
            path.unlink()


def validate_cleaned_dataset(clean_dir: Path, check_hashes: bool = True) -> dict[str, Any]:
    """Scan cleaned_data splits, validate class alignment, and verify zero cross-split leakage."""
    class_file = clean_dir / "class_names.json"
    class_names = (
        json.loads(class_file.read_text(encoding="utf-8"))
        if class_file.exists()
        else sorted([d.name for d in (clean_dir / "train").iterdir() if d.is_dir()])
    )

    records: list[dict[str, Any]] = []
    hashes_by_split: dict[str, set[str]] = defaultdict(set)
    corrupted: list[str] = []

    for split in ("train", "val", "test"):
        split_dir = clean_dir / split
        if not split_dir.is_dir():
            raise FileNotFoundError(f"Missing split directory: {split_dir}")
        found = sorted([d.name for d in split_dir.iterdir() if d.is_dir()])
        if found != class_names:
            raise ValueError(f"Class mismatch in split '{split}': {set(found) ^ set(class_names)}")

        for cls_name in class_names:
            for p in sorted((split_dir / cls_name).iterdir()):
                if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                    records.append(
                        {
                            "path": str(p),
                            "filename": p.name,
                            "class_name": cls_name,
                            "split": split,
                            "size_kb": p.stat().st_size / 1024.0,
                        }
                    )
                    if check_hashes:
                        h = hashlib.md5(p.read_bytes()).hexdigest()
                        hashes_by_split[split].add(h)
                        try:
                            with Image.open(p) as im:
                                im.verify()
                        except Exception:
                            corrupted.append(str(p))

    df = pd.DataFrame(records)
    overlap_tv = len(hashes_by_split["train"] & hashes_by_split["val"]) if check_hashes else 0
    overlap_tt = len(hashes_by_split["train"] & hashes_by_split["test"]) if check_hashes else 0
    overlap_vt = len(hashes_by_split["val"] & hashes_by_split["test"]) if check_hashes else 0

    label2id = {c: i for i, c in enumerate(class_names)}
    id2label = {i: c for i, c in enumerate(class_names)}

    return {
        "clean_dir": str(clean_dir),
        "class_names": class_names,
        "label2id": label2id,
        "id2label": id2label,
        "df": df,
        "split_counts": {k: int(v) for k, v in df["split"].value_counts().to_dict().items()},
        "corrupted_count": len(corrupted),
        "corrupted_files": corrupted,
        "cross_split_md5_overlap": {
            "train_val": overlap_tv,
            "train_test": overlap_tt,
            "val_test": overlap_vt,
        },
        "leak_free": (overlap_tv == 0 and overlap_tt == 0 and overlap_vt == 0 and len(corrupted) == 0),
    }


def load_external_eval_manifest(external_dir: Path, ood_dir: Path) -> dict[str, Any]:
    """Inspect optional external eval set and OOD set without fabricating entries."""
    ext_records = []
    if external_dir.exists():
        meta_csv = external_dir / "labels.csv"
        if meta_csv.exists():
            ext_df = pd.read_csv(meta_csv)
            for row in ext_df.to_dict(orient="records"):
                img_path = external_dir / str(row.get("filename", ""))
                if img_path.exists():
                    ext_records.append({**row, "path": str(img_path)})
        else:
            for cls_dir in sorted(external_dir.iterdir()):
                if cls_dir.is_dir() and cls_dir.name in CANONICAL_CLASSES:
                    for p in sorted(cls_dir.iterdir()):
                        if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                            ext_records.append(
                                {
                                    "path": str(p),
                                    "class_name": cls_dir.name,
                                    "source": "manual_folder",
                                    "license": "verify_before_publish",
                                }
                            )

    ood_records = []
    if ood_dir.exists():
        for p in sorted(ood_dir.rglob("*")):
            if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                ood_records.append({"path": str(p), "is_ood": True})

    return {
        "external_dir": str(external_dir),
        "ood_dir": str(ood_dir),
        "external_count": len(ext_records),
        "ood_count": len(ood_records),
        "external_records": ext_records,
        "ood_records": ood_records,
        "ready": len(ext_records) > 0,
    }


def extract_zip_safely(zip_path: Path, dest_parent: Path) -> Path:
    dest_parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path, "r") as zf:
        zf.extractall(dest_parent)
    if is_valid_clean_dir(dest_parent / "cleaned_data"):
        return dest_parent / "cleaned_data"
    if is_valid_clean_dir(dest_parent):
        return dest_parent
    raise FileNotFoundError(f"Expected cleaned_data/train,val,test inside {zip_path}")
