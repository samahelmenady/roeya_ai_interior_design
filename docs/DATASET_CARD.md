# DATASET CARD — ROEYA Interior Design Styles (`roeya-cleaned-v1`)

## Source & Composition

- **Upstream Source:** Kaggle (`stepanyarullin/interior-design-styles`)
- **Total Raw Images:** 18,605 (`14,876` train + `3,729` test)
- **Cleaned Images (`data/cleaned_data/`):** 18,161 across **19 interior design style classes**
- **Classes (Canonical):** `asian`, `coastal`, `contemporary`, `craftsman`, `eclectic`, `farmhouse`, `french-country`, `industrial`, `mediterranean`, `mid-century-modern`, `modern`, `rustic`, `scandinavian`, `shabby-chic-style`, `southwestern`, `traditional`, `transitional`, `tropical`, `victorian`.

## Cleaning & Leakage Prevention

- **Corrupted Images:** 0 undecodable files.
- **Exact Deduplication:** 418 same-label duplicate copies removed via MD5 and EXIF-normalized RGB pixel SHA-256 hashes.
- **Cross-Label Conflicts Excluded:** 26 pixel-identical records carrying conflicting class labels excluded and logged in `data/cleaned_data/reports/label_conflicts.csv`.
- **Near-Duplicate Grouping:** 73 perceptual hash groups (256-bit pHash, Hamming distance <= 10, 148 images) constrained within single splits via group-aware splitting.
- **Cross-Split Overlap:** 0 MD5 overlaps, 0 pixel-hash overlaps, and 0 pHash groups spanning splits.

## Split Distribution (`seed=42`)

| Split | Images | Ratio | Purpose |
|---|---:|---:|---|
| `train` | 12,715 | 70.0% | Model training (with conservative train-only augmentation) |
| `val` | 2,720 | 15.0% | Early stopping, model selection, and temperature scaling |
| `test` | 2,726 | 15.0% | Frozen final evaluation only |

## External & Out-of-Distribution Evaluation Support

- `data/external_eval/` supports 100–200 manually verified interior design images (`labels.csv`: `filename,class_name,source,license`) sourced only from permissive licenses (CC0, Unsplash, Pexels, Wikimedia Commons).
- `data/external_ood/` supports out-of-distribution non-interior images to measure OOD rejection (AUROC on MSP and predictive entropy).

## Usage & Licensing Notes

- Upstream Kaggle dataset is intended for non-commercial research, academic, and portfolio purposes.
- Raw `data/` files (~1.38 GB) are excluded from Git via `.gitignore` and automatically downloaded via `kagglehub` or cached on Google Drive (`MyDrive/Roeya/data/cleaned_data.zip`) by Notebook 01.
