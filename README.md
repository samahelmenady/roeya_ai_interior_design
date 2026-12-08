# ROEYA (رؤيــة) — AI Interior Design & Furniture Assistant

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Backend-Flask%203.1-black?logo=flask)](https://flask.palletsprojects.com/)
[![ML](https://img.shields.io/badge/ML-CatBoost%20%7C%20XGBoost-orange)](https://catboost.ai/)
[![DL](https://img.shields.io/badge/DL-TensorFlow%20%2F%20TFLite-FF6F00?logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![AI](https://img.shields.io/badge/GenAI-Gemini%202.5%20%2B%20FLUX.2-4285F4)](https://aistudio.google.com/)

**ROEYA (رؤيــة)** is a bilingual (**English LTR / Arabic RTL**) full-stack AI interior design platform combining multimodal generative design (Google Gemini 2.5 Flash + Cloudflare Workers AI FLUX.2), machine-learning furniture price estimation in EGP, deep-learning visual furniture search, and an interactive furniture catalog & budget planner.

---

## Key Features

- **3-Stage AI Interior Design Studio:**
  1. **Vision Analysis (`gemini-2.5-flash`):** Extracts layout, finishes, lighting, and constraints from uploaded room photos and style references.
  2. **Concept & Material Breakdown (`gemini-2.5-flash`):** Generates structured design proposals, color palettes, furniture recommendations, and cost estimates (with deterministic offline fallback if API quota is unavailable).
  3. **Architectural Rendering (`@cf/black-forest-labs/flux-2-klein-9b`):** Produces high-resolution redesigned space visuals via Cloudflare Workers AI, with Print-to-PDF and image export.
- **Furniture Price Estimator (`Specifications` Tab):**
  - One-screen **12-category** selector with cascading filters (`category -> subcategory -> furniture_type -> series`), server-side spec bounds validation, and live USD→EGP pricing (`54.50 EGP/USD` loaded from `data/processed/exchange_rates.json`).
  - Returns estimated EGP price + real catalog product suggestions (`5` per row with **Load More**).
- **Deep Learning Visual Search (`Search by Image` Tab):**
  - Accepts **JPG, PNG, or WebP** images (`<= 10 MB`) validated on the server.
  - Classifies uploaded photos into **9 merged furniture classes** via TFLite, rejects non-furniture / low-confidence uploads (`422`), and retrieves visually similar catalog items using cosine similarity over `512`-dim embeddings (`5` per row with **Load More**).
- **Editorial Product View & Furniture Planner:**
  - Dedicated product detail page (`#product-details`) with multi-angle studio gallery, specs table, materials/care accordions, variant counts, and similar items.
  - Persistent navbar **Furniture Planner** dropdown (`#nav-planner-wrap`) to collect items and track total room budget in EGP.

---

## ML & DL Notebooks

### 1. Machine Learning — Furniture Price Prediction

| Track | Notebooks | Model / Scope | Verified Holdout Metrics |
|---|---|---|---|
| **Production UI Pipeline** *(active)* | [`notebooks/01_furniture_data_preparation.ipynb`](notebooks/01_furniture_data_preparation.ipynb) → [`04_ui_compatible_model.ipynb`](notebooks/04_ui_compatible_model.ipynb) | 24 UI-compatible features (`CatBoost_d8_i900_24_UI_features` saved to [`models/furniture_price_prediction_ui/best_model.joblib`](models/furniture_price_prediction_ui/best_model.joblib)) | `n = 3,737` · **R² = `0.8241`** · **MAE = `4,321.56 EGP`** · **RMSE = `8,853.18 EGP`** |
| **Modular 3-Phase Benchmark** | [`notebooks_ml/01_data_preparation.ipynb`](notebooks_ml/01_data_preparation.ipynb) → [`03_optimization_evaluation.ipynb`](notebooks_ml/03_optimization_evaluation.ipynb) | CPU GroupKFold comparison (`AdaBoost`, `GradientBoosting`, `XGBoost`, `CatBoost`, `Stacking + Ridge`) | Best (`CatBoost Original`): **R² = `0.8157`** · **MAE = `5,053.45 EGP`** · **RMSE = `9,860.91 EGP`** |

### 2. Deep Learning — Visual Furniture Classifier & Search

- **Notebook:** [`notebook_dl/Notebook_DL.ipynb`](notebook_dl/Notebook_DL.ipynb)
- **Dataset Preparation:** Cleaned IKEA US product imagery (`160 × 160 × 3` RGB), spare-parts filtered, original 12 categories merged into **9 classes** (`sofas_armchairs`, `beds_mattresses`, `tables_chairs_outdoor`, `cabinets_storage`, `office_furniture`, `kids_furniture`, `lighting`, `rugs_textiles`, `home_decor`), split using stratified group 7-fold splitting by product range to prevent leakage.
- **Architecture & Results (`1,307` test images):**
  - `MobileNetV2`: **`0.727`** test accuracy (`2.27M` params)
  - `EfficientNetV2B0`: **`0.735`** test accuracy (`5.93M` params)
  - **Averaged Ensemble (`chosen_model`):** **`0.758`** test accuracy (`0.753` val accuracy, `8,200,354` params, confidence threshold `0.50`)
- **Search Index Export (`pipeline/build_visual_search_index.py`):** Extracts dual-branch penultimate embeddings projected with `TruncatedSVD` (`512` dimensions) into `output_dl/model_search.tflite` and `output_dl/catalog_embeddings.npz`.

<details>
<summary>Interface Screenshots (Click to expand)</summary>

| Home & Bilingual Hero | Design Studio | Concept Output |
|---|---|---|
| ![Home](assets/readme/1.png) | ![Studio](assets/readme/3.png) | ![Result](assets/readme/5.png) |
| **12 Furniture Categories** | **Price Estimation & Suggestions** | **Arabic RTL Layout** |
| ![Categories](assets/readme/8.png) | ![Results](assets/readme/9.png) | ![Arabic](assets/readme/10.png) |

</details>

---

## Project Structure

```text
Roya01/
├── backend/
│   ├── app.py                          # Flask app factory & blueprint registration
│   ├── index.py                        # Vercel serverless WSGI entrypoint
│   ├── requirements.txt                # Core runtime dependencies
│   ├── api/                            # design_routes.py, furniture_routes.py, health_routes.py
│   ├── core/                           # config.py, exceptions.py, logging.py
│   ├── features/
│   │   ├── interior_design/            # schema, prompt_builder, image_analysis, concept & image gen
│   │   └── furniture/                  # catalog, grouping, prediction, recommendation, visual_search, translations
│   ├── providers/                      # gemini_provider.py, cloudflare_provider.py
│   ├── utils/                          # image_utils.py (MIME, size & magic-byte checks)
│   └── tests/                          # Unit & integration test suite (7 test modules)
├── frontend/
│   ├── index.html                      # Bilingual SPA markup (LTR / RTL)
│   ├── css/style.css                   # Design system, Estimator & Editorial Product styles
│   ├── js/                             # api.js, app.js, furniture_estimator.js
│   └── assets/                         # Category imagery, palettes, style references
├── models/
│   └── furniture_price_prediction_ui/  # Production 24-feature CatBoost model & metrics JSON/CSV
├── notebooks/                          # Production UI ML pipeline notebooks (01–04)
├── notebooks_ml/                       # 3-phase ML comparison notebooks (01–03) & metrics in artifacts/
├── notebook_dl/                        # Transfer-learning DL notebook (Notebook_DL.ipynb)
├── output_dl/                          # class_names.json (TFLite/Keras/NPZ weights kept local, git-ignored)
├── pipeline/                           # Catalog builder, visual search index builder & training scripts
├── benchmarks/image_generation/        # Cloudflare FLUX.2 generation benchmark scripts & assets
├── .env.example                        # Environment variable template
└── requirements.txt                    # Root requirements (runtime + pytest + notebooks)
```

---

## Setup & Running Locally

### 1. Install Dependencies

```bash
git clone https://github.com/samahelmenady/roeya_ai_interior_design.git
cd roeya_ai_interior_design
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux:        source .venv/bin/activate
pip install -r requirements.txt
```

> **Note:** Visual image search additionally requires `Pillow` and a TFLite runtime (`ai-edge-litert` or `tensorflow`), along with local `data/` and `output_dl/` artifacts (`*.keras`, `*.tflite`, `*.npz`, and `*.parquet` are excluded from Git).

### 2. Configure Environment Variables

Copy `.env.example` to `.env` (or `backend/.env`):

| Variable | Default / Required | Description |
|---|---|---|
| `GEMINI_API_KEY` | For Vision & Concept | Google AI Studio key (falls back deterministically if unset) |
| `GEMINI_VISION_MODEL` / `GEMINI_TEXT_MODEL` | `gemini-2.5-flash` | Gemini models for image analysis & concept generation |
| `CLOUDFLARE_ACCOUNT_ID` / `CLOUDFLARE_API_TOKEN` | For Image Rendering | Cloudflare Workers AI credentials |
| `CLOUDFLARE_IMAGE_MODEL` | `@cf/black-forest-labs/flux-2-klein-9b` | Image generation model (`flux-2-dev` also supported) |
| `FLASK_HOST` / `FLASK_PORT` / `FLASK_DEBUG` | `0.0.0.0` / `5000` / `0` | Local Flask server configuration |

### 3. Rebuild Local Catalog & Visual Index *(if setting up local data from raw parquet)*

```bash
python pipeline/build_furniture_catalog.py
python pipeline/build_visual_search_index.py
```

### 4. Start the App

```bash
python backend/app.py
```

Open **`http://127.0.0.1:5000`** (`GET /api/health` returns `{"status": "ok"}`).

---

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/` | Serves the bilingual frontend SPA |
| `GET` | `/api/health` | Health check |
| `POST` | `/api/generate-design` | 3-stage AI interior design pipeline |
| `GET` | `/furniture/categories` | Lists the 12 furniture categories (`?lang=en\|ar`) |
| `GET` | `/furniture/filters` | Cascading filters (`?category=...&subcategory=...&furniture_type=...&lang=en\|ar`) |
| `POST` | `/furniture/predict` | Estimates EGP price from UI specs |
| `POST` | `/furniture/recommend` | Returns paginated catalog matches (`limit`, `offset`, `sort_by`) |
| `GET` | `/furniture/products/<identifier>` | Full product details + grouped variants + similar items |
| `POST` | `/furniture/visual-search` | TFLite classification + visual similarity search (`multipart` or base64) |
| `GET` | `/furniture/images/<path:filename>` | Serves local catalog product imagery safely |

---

## Testing

Run the offline test suite (no external AI quota consumed):

```bash
python -m pytest backend/tests -k "not live" -q
```

- **Latest Verified Result:** **`91 passed, 5 deselected`** (covers schema/prompt builders, Arabic-English translations, Gemini & Cloudflare error/fallback handling, catalog grouping, strict ML/DL input & image validation, TFLite inference contracts, and UI filter/price endpoints).
- The `5` deselected tests in `backend/tests/test_cloudflare_service.py` target the live Cloudflare Workers AI API and can be run manually with `-k "live"`.
