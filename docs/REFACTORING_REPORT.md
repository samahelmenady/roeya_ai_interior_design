# ROEYA (`Roya01`) — Architecture Refactoring & Repository Cleanup Report

## 1. Summary

This refactoring reorganized `Roya01` from a flat, duplicated layout into a clean, modular Flask + Vanilla JS architecture while strictly preserving all protected ML notebooks, datasets, trained model artifacts, API contracts, and frontend UI/UX.

- **Deleted files:** `0` (100% Zero File Deletion Policy enforced via `archive/`).
- **Protected files integrity:** `28,928` files in `notebooks_us_2025/`, `data_ikea_us_2025/`, and `models/furniture_price_prediction_us_2025/` verified via SHA-256 checksums (`0` mismatches).
- **Active ML model verified:** `models/furniture_price_prediction_ui/best_model.joblib` (both active in production and referenced by `notebooks_us_2025/04_ui_compatible_model.ipynb`).

---

## 2. Old vs. New Project Structure

### Old Structure (Issues Found)
- Flat `backend/` with 11 service/route modules mixed with tests and `.env` loading duplicated in 4 files.
- Duplicate `_decode_data_uri` logic in `image_analysis_service.py` and `cloudflare_service.py`.
- `app.py` mixing Flask initialization, static serving, and 3-stage business orchestration.
- Disabled `stability_service.py` and redundant root `index.py` alongside `backend/index.py`.
- Legacy directories (`archive_dl/`, `notebooks_ml/`, `data/`, `models/furniture_price_prediction/`, `models/furniture_price_prediction_ui_backup/`, `reference/`) cluttering the repository root.
- Flat `frontend/` (`style.css`, `script.js`, `furniture_estimator.js` in root).
- Outdated `README.md` and `.vercelignore` missing `archive/` and root `.env`.

### New Modular Structure
- **`backend/core/`**: `config.py`, `exceptions.py`, `logging.py`
- **`backend/api/`**: `health_routes.py`, `design_routes.py`, `furniture_routes.py`
- **`backend/features/interior_design/`**: `service.py`, `schema.py`, `prompt_builder.py`, `image_analysis.py`, `concept_service.py`, `image_generation.py`
- **`backend/features/furniture/`**: `catalog_service.py`, `prediction_service.py`, `recommendation_service.py`, `translations.py`
- **`backend/providers/`**: `gemini_provider.py`, `cloudflare_provider.py`
- **`backend/utils/`**: `image_utils.py`
- **`backend/tests/`**: 6 unit & integration test modules
- **`frontend/css/` & `frontend/js/`**: `css/style.css`, `js/api.js`, `js/app.js`, `js/furniture_estimator.js`
- **`docs/`**: `ARCHITECTURE.md`, `API_DOCUMENTATION.md`, `REFACTORING_REPORT.md`
- **`archive/`**: All legacy/unused assets preserved with `archive/ARCHIVE_MANIFEST.md`

---

## 3. Protected Resources (Unchanged)

- `notebooks_us_2025/` (`catboost_info/`, `01_furniture_data_preparation.ipynb`, `02_feature_engineering.ipynb`, `03_model_training.ipynb`, `04_ui_compatible_model.ipynb`)
- `data_ikea_us_2025/` (`cleaned/`, `images/`, `processed/`, `products-us.jsonl`, `README.md`)
- `models/furniture_price_prediction_us_2025/`
- `models/furniture_price_prediction_ui/` (Active production model & dependency of `04_ui_compatible_model.ipynb`)

---

## 4. Moved & Modified Files

### Moved to `archive/`
See [`archive/ARCHIVE_MANIFEST.md`](../archive/ARCHIVE_MANIFEST.md) for the complete table and PowerShell restoration commands:
- `archive_dl/` -> `archive/backups/archive_dl/`
- `notebooks_ml/` -> `archive/legacy_notebooks/notebooks_ml/`
- `data/` -> `archive/legacy_datasets/data/`
- `models/furniture_price_prediction/` -> `archive/legacy_models/furniture_price_prediction/`
- `models/furniture_price_prediction_ui_backup/` -> `archive/backups/furniture_price_prediction_ui_backup/`
- `reference/` -> `archive/unused_assets/reference/`
- `index.py` -> `archive/legacy_backend/root_index.py`
- `backend/stability_service.py` -> `archive/legacy_backend/stability_service.py`
- Legacy flat `backend/*.py` service modules -> `archive/legacy_backend/`

### Reorganized & Updated
- `backend/app.py`, `backend/core/*`, `backend/api/*`, `backend/features/*`, `backend/providers/*`, `backend/utils/*`
- `backend/tests/test_*.py` (updated imports to modular paths)
- `frontend/index.html`, `frontend/css/style.css`, `frontend/js/api.js`, `frontend/js/app.js`, `frontend/js/furniture_estimator.js`
- `.vercelignore`, `README.md`, `docs/ARCHITECTURE.md`, `docs/API_DOCUMENTATION.md`

---

## 5. Verification & Test Results

- **Backend Offline Test Suite (`python -m pytest backend/tests -v -k "not live"`):** `74 passed, 5 deselected (live API tests skipped to avoid consuming Cloudflare image quota)`.
- **ML Prediction & Recommendation Parity:** `predict_furniture_price` (`sofas_armchairs`, `Three-seat sofa`, `210x90x80`) returned `19415.7 EGP` before and after refactoring; `recommend_furniture` returned `4` items.
- **Local Server Smoke Tests (`http://127.0.0.1:5000`):**
  - `GET /` -> `200`
  - `GET /api/health` -> `200` (`{"status": "ok"}`)
  - `GET /css/style.css`, `/js/api.js`, `/js/app.js`, `/js/furniture_estimator.js`, `/assets/images/hero-design.jpeg` -> `200`
  - `GET /furniture/categories` -> `200` (`12` categories)
  - `GET /furniture/filters?category=sofas_armchairs` -> `200`
  - `POST /furniture/predict` -> `200` (`19415.7 EGP`)
  - `POST /furniture/recommend` -> `200` (`4` items)
  - `POST /api/generate-design` (`{}`) -> `400`

### Known Pre-Existing / Unexecuted Items
- `tests/test_pipeline.py::TestNotebooksAndStudyConfig::test_two_kaggle_notebooks_exist_with_valid_json_and_ast` failed in baseline (`notebooks/` was already removed in git prior to refactoring).
- Live Cloudflare image-upload tests (`TestLiveApi` in `backend/tests/test_cloudflare_service.py`) were deselected during final verification to avoid unnecessary daily Neurons quota consumption.
