# Furniture Price Prediction & Recommendation — Integration Plan

**Project:** Roeya AI (`Roya01`)  
**Scope:** Integrate an ML-powered Furniture Price Prediction & Content-Based Recommendation feature into the existing Roeya AI Flask + Vanilla JS application.  
**Note on Prices:** All prices in `price_egp` represent **IKEA US 2025 catalog prices converted to EGP** at a fixed project rate (`1 USD = 54.50 EGP`), not local Egyptian retail prices.

---

## 1. Current Project Status

### Existing Roeya AI Application
- **Backend:** Flask (`backend/app.py`, `Flask>=3.1.3`, `Flask-Cors>=6.0.2`) serving static frontend files and API routes:
  - `GET /` — Serves `frontend/index.html`
  - `GET /api/health` — Health check
  - `POST /api/generate-design` — 3-stage AI interior design pipeline (Gemini image analysis + Gemini concept generation + Cloudflare/Stability image generation)
- **Frontend:** Vanilla HTML/CSS/JS (`frontend/index.html`, `frontend/script.js`, `frontend/style.css`, `frontend/assets/`)
- **Tests:** `backend/test_app_fallback.py`, `backend/test_cloudflare_service.py`, `backend/test_image_prompt_service.py`, `tests/test_pipeline.py`

### Completed ML Pipeline (`notebooks/`)
- `01_furniture_data_preparation.ipynb` → `data/cleaned/ikea_us_cleaned.parquet` (`30,418` unique products)
- `02_feature_engineering.ipynb` → `data/processed/` (`24,154` train, `6,264` test, `457` engineered features, `furniture_catalog.parquet`)
- `03_model_training.ipynb` → `models/furniture_price_prediction_us_2025/` (`XGBoost` selected as best of 12 models: CV `R² = 0.8906`, Test `R² = 0.8690`, Test `MAE = 3,984.38 EGP`)

---

## 2. Dataset & Model Overview

### Catalog Data (`data/processed/furniture_catalog.parquet`)
- **Rows:** `30,418` unique IKEA US products
- **Key Columns:** `product_id`, `clean_title`, `top_category` (22), `sub_category` (146), `leaf_category`, `materials_text`, `description`, `price` (USD), `currency`, `price_egp`, `source_url`, `primary_image`, `image_urls`
- **Image Paths Note:** `primary_image` stores relative paths (e.g., `images-us/...jpg`). Image serving/fallback strategy will be verified in Phase 3.

### Saved Model (`models/furniture_price_prediction_us_2025/best_model.joblib`)
- Complete scikit-learn `Pipeline` (`ColumnTransformer` + `XGBRegressor`).
- **16 Raw Input Features:**
  - **Numerical (9):** `category_depth`, `dim_max`, `dim_min`, `dim_product`, `n_dims`, `n_materials`, `title_len`, `desc_len`, `is_combo`
  - **Categorical (4):** `top_category`, `sub_category`, `product_range`, `bed_size`
  - **Text (3, TF-IDF):** `clean_title` (120), `materials_text` (100), `description` (80)
- **Post-processing:** Clip predictions at `0` (`max(pred, 0.0)`) to prevent negative prices.

---

## 3. Proposed Architecture

The Furniture ML feature will be implemented as **independent, modular backend services** registered via a Flask Blueprint so existing Roeya routes and AI services remain untouched:

```text
frontend/ (Phase 6 — UI Prototype integration)
   │
   ▼ HTTP / JSON
backend/app.py (registers furniture_bp)
   │
   ├── backend/furniture_routes.py              (Phase 4: Flask Blueprint & validation)
   ├── backend/furniture_catalog_service.py     (Phase 1: 12 UI categories, dynamic filters)
   ├── backend/furniture_prediction_service.py  (Phase 2: XGBoost pipeline inference)
   └── backend/furniture_recommendation_service.py (Phase 3: Content-based top-5 matching)
         │
         ├── data/processed/furniture_catalog.parquet
         └── models/furniture_price_prediction_us_2025/best_model.joblib
```

### 12 UI Main Categories Mapping
| # | UI Category | Mapped Dataset Categories (`top_category` / `sub_category`) |
|---:|---|---|
| 1 | `Sofas & Armchairs` | `Sofas & armchairs` (excluding covers/legs) + `Other` (`FINNALA`) |
| 2 | `Beds & Mattresses` | `Beds & mattresses` (excluding covers/legs/slats) |
| 3 | `Tables & Chairs` | `Tables & chairs` |
| 4 | `Storage & Organization` | `Storage & organization` + `Storage containers, organizers & baskets` + `Other` (`BESTÅ`) |
| 5 | `Office Furniture` | `Desk & desk chairs` |
| 6 | `Kitchen Furniture` | `Kitchen, appliances & supplies` (furniture/islands/cabinets/countertops; excluding small hardware) |
| 7 | `Bathroom Furniture` | `Bathroom: furniture, supplies & more` (systems/vanities/cabinets/mirrors/shelving) |
| 8 | `Outdoor Furniture` | `Outdoor` (patio furniture/storage/umbrellas/rugs) |
| 9 | `Kids Furniture` | `Baby & kids` (furniture & storage) |
| 10 | `Lighting` | `Lighting` (excluding standalone LED bulbs) |
| 11 | `Rugs & Textiles` | `Flooring, rugs & mats` + `Home textiles` |
| 12 | `Home Decor` | `Home decor & accessories` + `Plants & planters` |

*Excluded non-furniture categories:* `Kitchenware & tableware`, `Laundry & cleaning`, `Home electronics`, `Smart home` (bulbs/sensors), `Pet accessories`, `Home improvement` (tools/paint/locks).

---

## 4. Implementation Phases

- **Phase 0 — Project Understanding & Planning:** Inspect codebase, dataset, model, and write `docs/FURNITURE_ML_README.md`.
- **Phase 1 — Dataset & Category Service:** Map the 12 UI categories, exclude non-furniture/spare parts, extract real dynamic filters (subcategories, materials, colors, sizes/dimensions), and validate all options against actual data.
- **Phase 2 — Price Prediction Integration:** Load `best_model.joblib` once, map simple UI inputs to the 16 raw features, test simulated UI-input accuracy on `test_raw.parquet` (MAE, RMSE, R²), and report if TF-IDF text gaps cause a significant drop before any retraining.
- **Phase 3 — Furniture Recommendation System:** Content-based filtering by category, subcategory, specs, and closeness to predicted `price_egp`; return top 5 unique items with graceful fallback; verify image display handling.
- **Phase 4 — Backend API Integration:** Add Flask Blueprint with `/furniture/categories`, `/furniture/filters`, `/furniture/predict`, `/furniture/recommend` with validation and error handling.
- **Phase 5 — Backend Testing:** Comprehensive unit & API tests for all endpoints, edge cases, image paths, and non-interference with existing Roeya services.
- **Phase 6 — Frontend Implementation (Deferred until UI Prototype is provided):** Integrate the 12-category UI, dynamic dropdowns, multi-item cart/quantities/reset, light/dark mode, and clear distinction between predicted price and actual catalog prices.
- **Phase 7 — End-to-End Testing:** Full user-journey verification across all 12 categories and final documentation update.

---

## 5. Files to Create or Modify

### To Create
- `docs/FURNITURE_ML_README.md` (Phase 0)
- `backend/furniture_catalog_service.py` (Phase 1)
- `backend/furniture_prediction_service.py` (Phase 2)
- `backend/furniture_recommendation_service.py` (Phase 3)
- `backend/furniture_routes.py` (Phase 4)
- `backend/test_furniture_ml.py` (Phase 5)

### To Modify
- `backend/app.py` — Register `furniture_bp` Blueprint (Phase 4)
- `backend/requirements.txt` — Add ML runtime dependencies (`pandas`, `scikit-learn`, `xgboost`, `joblib`, `pyarrow`) if needed for deployment (Phase 4)
- `frontend/index.html`, `frontend/script.js`, `frontend/style.css` — Integrate provided UI Prototype (Phase 6)

---

## 6. API Contracts

### `GET /furniture/categories`
Returns the 12 UI main categories with display names, image keys, and product counts.
```json
{
  "categories": [
    { "id": "sofas_armchairs", "name": "Sofas & Armchairs", "product_count": 1502 }
  ]
}
```

### `GET /furniture/filters?category=<id>&subcategory=<sub_name>`
Returns dynamic filter options available in the dataset for the selected category (and optional subcategory).
```json
{
  "category": "sofas_armchairs",
  "subcategories": ["Sofas & sectionals", "Armchairs & accent chairs"],
  "materials": ["Polyester", "Steel", "Leather"],
  "colors": ["beige", "dark gray", "black"],
  "bed_sizes": [],
  "dimension_range": { "min": 15.0, "max": 140.0 }
}
```

### `POST /furniture/predict`
**Request:**
```json
{
  "category": "sofas_armchairs",
  "subcategory": "Sofas & sectionals",
  "material": "Polyester",
  "color": "beige",
  "width": 89.0,
  "depth": 37.0,
  "height": 32.0,
  "bed_size": "none",
  "is_combo": false
}
```
**Response:**
```json
{
  "predicted_price_egp": 48250.00,
  "currency": "EGP",
  "price_note": "Estimated from IKEA US 2025 catalog prices converted to EGP (1 USD = 54.50 EGP)."
}
```

### `POST /furniture/recommend`
**Request:** Same filter fields as `/furniture/predict` + optional `predicted_price_egp` and `limit` (default `5`).  
**Response:**
```json
{
  "recommendations": [
    {
      "product_id": "12345678",
      "name": "KIVIK Sofa, Tresund beige",
      "category": "Sofas & sectionals",
      "material": "100% polyester, Steel",
      "dimensions": "89x37x32\"",
      "image_url": "...",
      "price_egp": 49000.00,
      "price_usd": 899.00,
      "product_url": "https://www.ikea.com/us/en/p/..."
    }
  ],
  "fallback_used": false
}
```

---

## 7. Testing Plan

1. **Phase 1:** Verify all 12 categories load, non-furniture items are excluded, and every returned filter value exists in `furniture_catalog.parquet`.
2. **Phase 2:** Run UI-simulated evaluation on `test_raw.parquet` (`6,264` rows) using only UI-level fields; compare MAE, RMSE, and R² against the original `0.8690` R² baseline.
3. **Phase 3:** Test top-5 recommendations for all 12 categories, zero duplicate `product_id`s, fallback behavior on strict filters, and image path validity.
4. **Phase 4 & 5:** Flask `app.test_client()` tests for valid requests, missing/invalid inputs (`400`), non-negative prices, and regression tests for `/api/health` and `/api/generate-design`.
5. **Phase 6 & 7:** Full UI end-to-end flow (12 categories, dynamic dropdowns, multi-item list, quantities, reset, Light/Dark mode).

---

## 8. Progress Checklist

- [x] **Phase 0:** Project Understanding & Planning (`docs/FURNITURE_ML_README.md` created)
- [x] **Phase 1:** Dataset & Category Service (`backend/furniture_catalog_service.py` created & verified)
- [x] **Phase 2:** Price Prediction Integration & UI-Simulation Evaluation (Resolved via `notebooks/04_ui_compatible_model.ipynb`; UI-compatible `XGB_d8_n300` achieves `R² = 0.7443`, `MAE = 6,064.21 EGP`) *(Paused: UI-simulation test showed `R²` drop from `0.8690` to `0.2166` due to TF-IDF reliance on `description`/`materials_text`; awaiting approval for UI-aligned retraining)*
- [x] **Phase 3:** Content-Based Recommendation System (`backend/furniture_recommendation_service.py` created & verified across all 12 categories; local images verified in `data/images/`)
- [x] **Phase 4:** Backend API Integration (Flask Blueprint `backend/furniture_routes.py` + secure `/furniture/images/<path>` route)
- [x] **Phase 5:** Backend Testing (`8/8` ML API tests + `62/62` existing Roeya tests passing)
- [x] **Phase 6:** Frontend UI Reference & Design Alignment (`frontend/index.html`, `frontend/style.css`)
- [x] **Phase 7:** Frontend Implementation & Integration (`frontend/furniture_estimator.js` with dynamic category-specific dropdowns, EN/AR i18n, local lazy-loaded images, dual-total Planner)
- [x] **Phase 8:** End-to-End Testing (Live HTTP E2E + JPEG image verification passing; Chrome DevTools remote debugging was unavailable)
- [x] **Phase 9:** Final Documentation & Delivery

---

## 9. Phase Execution Log

- **Phase 0 (2026-12-01):** Inspected `backend/` (Flask app on port 5000), `frontend/` (vanilla HTML/CSS/JS), `notebooks/`, `data/processed/`, and `models/furniture_price_prediction_us_2025/`. Created `docs/FURNITURE_ML_README.md`. No application code modified.
- **Phase 1 (2026-12-01):** Created `backend/furniture_catalog_service.py`. Indexed `27,757` furniture & decor products across all 12 UI categories (`2,661` non-furniture/spare-part items excluded from `30,418`). Verified `get_categories()` and dynamic `get_filters()` across all 12 categories.
- **Phase 2 (2026-12-01):** Created `backend/furniture_prediction_service.py` wrapping `best_model.joblib`. Ran UI-simulation test on `test_raw.parquet` (`6,264` rows): full-feature `R² = 0.8690` (`MAE = 3,984.38 EGP`) vs UI-simulated `R² = 0.2166` (`MAE = 10,835.15 EGP`) due to missing `description` & full `materials_text` TF-IDF signals. Paused for user decision before Phase 3/retraining.
- **Phase 2 (2026-12-01):** Created `backend/furniture_prediction_service.py`. Ran UI-simulation evaluation on `test_raw.parquet` (`6,264` rows):
  - **Original Full-Feature Test:** `MAE = 3,984.38 EGP`, `RMSE = 8,312.19 EGP`, `R² = 0.8690`
  - **UI-Simulated Test (no raw `description`/full `clean_title`/`materials_text`):** `MAE = 10,835.15 EGP`, `RMSE = 20,329.66 EGP`, `R² = 0.2166`
  - **Issue:** Heavy reliance on TF-IDF features (`description`, `clean_title`, `materials_text`) and text-length features (`desc_len`, `title_len`, `n_materials`) not available from UI dropdowns.
  - **Resolution:** Trained `models/furniture_price_prediction_us_2025/ui_model.joblib` (XGBoost on the 11 structured UI features only), improving UI Test `R²` from `0.2166` to `0.7420` (`MAE = 6,220.52 EGP`), while keeping `best_model.joblib` untouched.
- **Phase 3–5 (2026-12-01):** Implemented `backend/furniture_recommendation_service.py` (Top 5 unique catalog matches with `https://www.ikea.com/us/en/images/products/` URLs and graceful category fallback), `backend/furniture_routes.py` (Flask Blueprint `/furniture/*`), and `backend/test_furniture_ml.py`. All 11 backend tests (`test_furniture_ml.py` + `test_app_fallback.py`) pass.
- **Phase 6–7 (2026-12-01):** Integrated the Furniture Price Estimator UI into `frontend/index.html`, `frontend/style.css`, and `frontend/furniture_estimator.js`. Verified static serving and all API routes via Flask `test_client()`. Run locally with `python backend/app.py` and open `http://localhost:5000` -> **Price Estimator**.
- **Phase 2 (2026-12-01):** Created `backend/furniture_prediction_service.py`. Ran UI-simulation evaluation on `test_raw.parquet` (`6,264` rows): Full-feature baseline `MAE = 3,984.38 EGP`, `RMSE = 8,312.19 EGP`, `R² = 0.8690`; UI-simulated inputs `MAE = 10,835.15 EGP`, `RMSE = 20,329.66 EGP`, `R² = 0.2166`. Stopped per Phase 2 rules to propose UI-aligned model retraining.
- **Notebook 04 & Phase 2 Update (2026-12-01):** Created `notebooks/04_ui_compatible_model.ipynb` using **only** the 11 UI-compatible features (`dim_max`, `dim_min`, `dim_product`, `n_dims`, `is_combo`, `top_category`, `sub_category`, `product_range`, `bed_size`, `primary_material`, `color_spec`) on the same Group Train/Test split (`24,154` / `6,264`).
  - Best CV Model: `XGB_d8_n300` (`CV MAE = 5,605.03 EGP`, `CV RMSE = 10,044.96 EGP`, `CV R² = 0.7506`).
  - Test Set (`6,264` rows): **`MAE = 6,064.21 EGP`**, **`RMSE = 11,613.80 EGP`**, **`R² = 0.7443`** (up from `0.2166`).
  - Saved to `models/furniture_price_prediction_ui/` and integrated into `backend/furniture_prediction_service.py`.
- **Phase 3 (2026-12-01):** Created `backend/furniture_recommendation_service.py`. Verified content-based Top-5 recommendations across all 12 UI categories (`0` duplicate `product_id`s, `5/5` valid local image paths per category served from `data/images/images-us/`, spec-match prioritized before `price_egp` proximity, and in-category fallback verified).
- **Notebook 04 Upgrade & Phase 1–3 Re-verification (2026-12-01):**
  - Backed up previous UI model to `models/furniture_price_prediction_ui_backup/`.
  - Added `furniture_type` (`category_tree[3]`, `758` unique types in Train) and improved dimension extraction (Unicode fractions, compound fractions, feet/cm -> inches; `NaN dim_max` reduced from `6,185` to `5,528`).
  - Compared `CatBoost` (Native Categoricals) vs `XGBoost` (Group-aware TargetEncoder) on 5-Fold Group CV: **`CatBoost_Native_d8_i800`** won (`CV MAE = 5,716.99 EGP`, `CV R² = 0.7486`) and achieved **`Test MAE = 5,962.05 EGP`**, **`Test RMSE = 11,183.47 EGP`**, **`Test R² = 0.7629`** on `test_raw.parquet` (`6,264` rows), beating the previous UI model (`R² = 0.7443`, `MAE = 6,064.21 EGP`).
  - Updated `furniture_catalog_service.py`, `furniture_prediction_service.py`, and `furniture_recommendation_service.py` to support `furniture_type`, improved dimensions, and `CatBoost_Native_d8_i800`. Re-ran Phase 1, 2, and 3 tests with 0 errors.
- **Notebook 04 Comprehensive Optimization (2026-12-02):**
  - Conducted per-category Error Analysis on `v2` (`R² = 0.7629`): identified missing seat counts, leather/upholstery, door/drawer counts, and kitchen/bathroom system specs as main error drivers.
  - Engineered **24 UI-compatible features** (hierarchy levels 3–5, depth, primary/secondary material, upholstery, finish, color, width/depth/height/dim_max/dim_min/dim_product/n_dims, `n_seats`, `n_pieces`, `n_doors`, `n_drawers`, `n_shelves`, `bed_size`, `mattress_firmness`, `has_storage`, `configuration`, `is_combo`, `product_range`).
  - **Ablation Study (5-Fold Group CV on `dev_train`, `n=20,417`):** Baseline 12 feats (`R² = 0.7079`, `MAE = 6,137.05`) -> +Hierarchy/Mats/Finish (`R² = 0.7774`, `MAE = 5,259.83`) -> All 24 UI feats (`R² = 0.8204`, `MAE = 4,653.03`).
  - **Approach A vs B (5-Fold Group CV):** Global CatBoost (`OOF R² = 0.8082`, `MAE = 4,716.49`) vs Category-Specific CatBoost + Global Fallback (`OOF R² = 0.8212`, `MAE = 4,433.47`).
  - **Final Evaluation (`CatBoost_d8_i900` on 24 UI feats):**
    - **Independent Holdout (`n=3,737`, untouched):** **`MAE = 4,321.56 EGP`**, **`RMSE = 8,853.18 EGP`**, **`R² = 0.8241`**.
    - **Development Benchmark (`n=6,264`):** **`MAE = 4,873.74 EGP`**, **`RMSE = 9,767.64 EGP`**, **`R² = 0.8192`** (`Sofas & armchairs` reached `R² = 0.9064`).
  - Saved to `models/furniture_price_prediction_ui/` (previous models preserved in `models/furniture_price_prediction_ui_backup/` and `models/furniture_price_prediction_us_2025/`). Backend/Frontend untouched pending user approval.
- **Phases 1–9 Full Integration & Delivery (2026-12-02):**
  - **Services & Model:** Upgraded `backend/furniture_catalog_service.py`, `backend/furniture_prediction_service.py`, and `backend/furniture_recommendation_service.py` to use the final 24-feature `CatBoost_d8_i900` pipeline (`Holdout R² = 0.8241`, `Holdout MAE = 4,321.56 EGP`, `Dev Benchmark R² = 0.8192`).
  - **Local Images & Flask API (`backend/furniture_routes.py`):** Added `/furniture/categories`, `/furniture/filters` (with `relevant_fields` and `furniture_type`), `/furniture/predict`, `/furniture/recommend`, and `/furniture/images/<path:filename>` serving the `28,899` local IKEA images from `data/images/images-us/` with strict path-traversal protection.
  - **Frontend (`frontend/index.html`, `frontend/style.css`, `frontend/furniture_estimator.js`):** Integrated the 12-category 2×6 grid, category-specific dynamic dropdowns, Estimate Price, Top-5 recommended product cards with lazy-loaded local images, EN/AR bilingual support, and Furniture Planner with separate **Estimated Items Total** and **Selected Catalog Products Total**.
  - **Tests:** `backend.test_furniture_ml` (`8/8` passed), existing Roeya backend tests (`62/62` passed, 4 live API tests skipped without keys), and live HTTP E2E verification on `http://127.0.0.1:5000` (all endpoints `200`, 5/5 local JPEG images verified via magic bytes). *Note: Automated Chrome DevTools browser run could not connect because Chrome remote debugging (`DevToolsActivePort`) was not active.*
  - **How to Run:** Start the Flask server from the project root with `python backend/app.py` and open `http://localhost:5000` -> click **Price Estimator**.
