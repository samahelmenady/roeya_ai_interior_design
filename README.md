<div align="center">
  <img src="frontend/assets/images/hero-design.jpeg" alt="ROEYA Logo" width="130" />
  <h1>ROEYA | رؤيــة</h1>
  <p><strong>Bilingual AI Interior Design Assistant &amp; Furniture Price Estimator</strong></p>

  [![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
  [![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
  [![Gemini](https://img.shields.io/badge/Google_Gemini-2.5_Flash-4285F4?style=flat-square&logo=google&logoColor=white)](https://ai.google.dev)
  [![Cloudflare](https://img.shields.io/badge/Cloudflare_Workers_AI-FLUX.2-F38020?style=flat-square&logo=cloudflare&logoColor=white)](https://developers.cloudflare.com/workers-ai/)
  [![CatBoost](https://img.shields.io/badge/CatBoost-Price_Estimator-FFCC00?style=flat-square)](https://catboost.ai)
</div>

---

## Project Overview

**ROEYA (رؤيــة)** is a bilingual (**English LTR / Arabic RTL**) web application designed for interior designers, architects, decor engineers, and clients. It unifies two core workflows inside a single-page application served by Flask:

1. **AI Interior Design Concept & Visualization:** Collects structured spatial requirements, style preferences, color constraints, lighting setups, and optional reference images, then synthesizes a design brief and renders an interior visualization.
2. **Furniture Price Estimation & Catalog Recommendations:** Predicts furniture prices in Egyptian Pounds (**EGP**) using a trained CatBoost regression pipeline (`IKEA US Products 2025` dataset) and surfaces matching real catalog products with local product imagery.

---

## Screenshots

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/1.png" alt="ROEYA Landing Hero" width="100%" />
      <br /><sub><b>1. Landing Page (Arabic RTL)</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/2.png" alt="How ROEYA Works" width="100%" />
      <br /><sub><b>2. Workflow Overview</b></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/3.png" alt="Project Type Selection" width="100%" />
      <br /><sub><b>3. Project Type Selection</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/4.png" alt="Multimodal Image Uploads" width="100%" />
      <br /><sub><b>4. Reference Image Uploads</b></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/5.png" alt="Design Style Selection (4x2 Grid)" width="100%" />
      <br /><sub><b>5. Design Style Selection (8 Styles + Custom)</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/6.png" alt="Color Palette & Brand Identity" width="100%" />
      <br /><sub><b>6. Color Palette &amp; Brand Identity</b></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/7.png" alt="Olive & Cream Palette Preview" width="100%" />
      <br /><sub><b>7. Live Palette Preview</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/8.png" alt="Editorial Design Results Showcase" width="100%" />
      <br /><sub><b>8. Editorial Design Results View (Static Showcase Preview)</b></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/9.png" alt="Furniture Price Estimator Categories & Planner" width="100%" />
      <br /><sub><b>9. Furniture Estimator (12 Categories &amp; Room Planner)</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/10.png" alt="Furniture Price Prediction & Catalog Recommendations" width="100%" />
      <br /><sub><b>10. EGP Price Prediction &amp; Catalog Recommendations</b></sub>
    </td>
  </tr>
</table>

---

## Key Features

- **Bilingual SPA (EN / AR):** Instant switching between English (LTR) and Arabic (RTL) across forms, results, and the furniture estimator without page reloads.
- **Four Tailored Project Workflows:** Dedicated requirement forms for **Residential**, **Commercial**, **Administrative**, and **Hospitality** spaces.
- **8 Curated Design Styles + Custom Direction:** Interactive visual style selection with an option to specify custom styles.
- **Multimodal Image Uploads:** Optional **Space Photo** (geometry preservation), **Style Reference** (visual language extraction), and **Brand Logo** (up to 10 MB; JPEG, PNG, WebP, GIF, and SVG for logos).
- **Resilient 3-Stage AI Design Pipeline:** Combines Gemini Vision analysis, Gemini structured concept generation (with deterministic fallback that preserves all user inputs and visual analysis signals), and Cloudflare Workers AI (`FLUX.2`) image rendering.
- **Editorial Results Workspace:** Interactive proportional HEX color palette (click-to-copy), 3-column Materials / Furniture / Lighting breakdown, image zoom modal, regenerate & download controls, copyable generation prompt, and print-to-PDF export.
- **Furniture Price Estimator & Recommendations:** Collapsible Atelier-style filter sidebar across **12 furniture categories**, dynamic cascading filters, EGP price prediction, and paginated catalog recommendations (`6` items per load, sortable by match or price).

---

## Technology Stack

| Layer | Technologies |
|---|---|
| **Frontend** | Vanilla HTML5, CSS3, JavaScript (ES2020), SPA Routing, Print-to-PDF |
| **Backend** | Python 3.10+, Flask 3.1, Flask-CORS, `python-dotenv`, Vercel-ready WSGI (`backend/index.py`) |
| **Vision & Design Concept** | Google Gemini API (`google-genai`, `gemini-2.5-flash` for Vision & JSON Concept) |
| **Image Generation** | Cloudflare Workers AI (`@cf/black-forest-labs/flux-2-klein-9b` default, `@cf/black-forest-labs/flux-2-dev` supported) |
| **ML & Data Runtime** | `scikit-learn`, `catboost`, `xgboost`, `pandas`, `pyarrow`, `joblib` |
| **Testing** | `pytest` & `unittest` (74 unit/integration tests + 5 optional live API tests) |

---

## System Architecture

```mermaid
flowchart LR
    UI["Frontend SPA<br/>(frontend/index.html, css/, js/)"] -->|"HTTP / JSON"| API["Flask App<br/>(backend/app.py)"]
    API --> Health["health_routes.py<br/>GET /, GET /api/health"]
    API --> Design["design_routes.py<br/>POST /api/generate-design"]
    API --> Furn["furniture_routes.py<br/>/furniture/*"]

    Design --> Pipe["Interior Design Service<br/>(3-Stage Pipeline)"]
    Pipe -->|"Stage 1 & 2"| Gemini["Google Gemini 2.5 Flash<br/>+ Deterministic Fallback"]
    Pipe -->|"Stage 3"| CF["Cloudflare Workers AI<br/>(FLUX.2)"]

    Furn --> Cat["Catalog & Recommendation<br/>(data/processed/furniture_catalog.parquet)"]
    Furn --> Pred["Price Prediction Service<br/>(models/furniture_price_prediction_ui/best_model.joblib)"]
    Furn --> Imgs["Local Product Images<br/>(data/images/images-us/)"]
```

---

## AI Image Generation Pipeline

Every `POST /api/generate-design` request runs through a deterministic 3-stage pipeline in `backend/features/interior_design/`:

```mermaid
sequenceDiagram
    participant U as User / Frontend
    participant S as Validation & Conflict Resolver
    participant V as Stage 1: Gemini Vision
    participant C as Stage 2: Gemini Concept / Fallback
    participant P as Prompt Builder
    participant I as Stage 3: Cloudflare FLUX.2

    U->>S: Form fields + optional uploads (spacePhoto, styleReference, brandLogo)
    S->>V: Analyze spacePhoto & styleReference (if provided)
    V-->>C: detected_room_type, space_notes, style_palette, materials, mood
    C-->>P: Structured JSON concept (or input-preserving fallback on 503/504/429)
    P->>I: Translated EN architectural prompt + binary image_0..image_2 + width/height/steps
    I-->>U: Base64 rendered image + full design summary (or explicit error on HTTP 429)
```

1. **Normalization & Conflict Resolution (`schema.py`):** Validates required fields (`project_name`, `project_type`, `space_type`/`business_type`), resolves conflicting color/style choices, and translates Arabic design terms into English (`prompt_builder.py`).
2. **Stage 1 — Reference Image Analysis (`image_analysis.py`):** Uses `gemini-2.5-flash` to inspect `spacePhoto` (architectural structure, doors, windows, current condition) and `styleReference` (palette, materials, mood).
3. **Stage 2 — Design Concept (`concept_service.py`):** Generates a structured JSON concept (`design_brief`, `color_palette`, `materials`, `furniture_suggestions`, `lighting_suggestions`, `image_generation_prompt`). On temporary Gemini errors (`503`, `504`, `429`, invalid JSON, or missing key), `build_fallback_design_concept` synthesizes the concept directly from all user inputs and Stage 1 analysis without inventing generic overrides.
4. **Stage 3 — Image Rendering (`image_generation.py` & `cloudflare_provider.py`):** Builds a structured prompt (prioritizing explicit user selections and architectural preservation instructions when `spacePhoto` is present) and sends a `multipart/form-data` request to Cloudflare Workers AI (`1024×1024` default, optional `CLOUDFLARE_IMAGE_STEPS`). Quota exhaustion (`HTTP 429`) and auth errors (`401`/`403`) fail immediately without retries or misleading static fallback images.

---

## Furniture Price Estimation & Recommendation

Located in `backend/features/furniture/`, this module powers the `#furniture-estimator` workspace:

- **12 Supported Categories:** `sofas_armchairs`, `beds_mattresses`, `tables_desks`, `chairs`, `storage_cabinets`, `kitchen_appliances`, `lighting`, `rugs_textiles`, `bathroom`, `outdoor`, `decor_mirrors`, `baby_kids`.
- **Cascading Dynamic Filters (`catalog_service.py`):** Loads `data/processed/furniture_catalog.parquet` and returns valid subcategories, furniture types, materials, colors, and dimension ranges per selection.
- **Price Prediction (`prediction_service.py`):** Loads `models/furniture_price_prediction_ui/best_model.joblib`, converts user specifications into the model's feature vector, predicts USD price, and converts to **EGP** using `data/processed/exchange_rates.json`.
- **Catalog Recommendations (`recommendation_service.py`):** Scores and ranks matching IKEA products, serving paginated results (`offset`, `limit`, `sort_by=match|price_asc|price_desc`) and local images via `GET /furniture/images/<filename>`.

---

## Machine Learning Methodology

Training notebooks in [`notebooks/`](notebooks/) implement a leak-free, group-aware tabular ML pipeline:

| Notebook | Purpose | Output |
|---|---|---|
| `01_furniture_data_preparation.ipynb` | Clean raw JSONL, parse dimensions/materials/colors, deduplicate products | `data/cleaned/ikea_us_cleaned.parquet` (`30,418` unique products) |
| `02_feature_engineering.ipynb` | Group-aware train/test split & 457 engineered tabular/text features | `data/processed/` (`24,154` train / `6,264` test) |
| `03_model_training.ipynb` | 5-Fold Group CV benchmark across 12 regressors (full feature set) | `models/furniture_price_prediction_us_2025/` |
| `04_ui_compatible_model.ipynb` | Train & validate UI-compatible models using only UI-collectible inputs | `models/furniture_price_prediction_ui/best_model.joblib` |

### Verified Model Metrics

**Active Production Model (`models/furniture_price_prediction_ui/model_metrics.json`):**
- **Model:** `CatBoost_d8_i900_24_UI_features` (`CatBoostRegressor`, `depth=8`, `iterations=900`, `learning_rate=0.06`, `11.89 MB`)
- **Independent Holdout (`n = 3,737`):** `MAE = 4,321.56` | `RMSE = 8,853.18` | `R² = 0.8241`
- **Dev Benchmark (`n = 6,264`):** `MAE = 4,873.74` | `RMSE = 9,767.64` | `R² = 0.8192`

**Full-Feature Research Benchmark (`models/furniture_price_prediction_us_2025/model_metrics.json`):**
- **Best Model:** `XGBoost`
- **5-Fold Group CV:** `MAE = 3,724.02` | `RMSE = 6,668.95` | `R² = 0.8906`
- **Test Overall (`n = 6,264`):** `MAE = 3,984.38` | `RMSE = 8,312.19` | `R² = 0.8690`

---

## Dataset Information

**IKEA US Products 2025 Dataset**

- **Dataset Repository:** [https://huggingface.co/datasets/jeffreyszhou/ikea-us-products-2025](https://huggingface.co/datasets/jeffreyszhou/ikea-us-products-2025)
- **Product Images Archive:** [https://huggingface.co/datasets/jeffreyszhou/ikea-us-products-2025/blob/main/images-us.tar](https://huggingface.co/datasets/jeffreyszhou/ikea-us-products-2025/blob/main/images-us.tar)
- **Author:** Jeffrey Zhou (July 2025 snapshot of ~30,000 IKEA US products)
- **Raw Metadata (`products-us.jsonl`):** ~50 MB (`49.46 MB`)
- **Cleaned Dataset:** `30,418` unique products (`24,154` train / `6,264` test)
- **Product Images (`images-us/`):** ~5–8 GB (first hero image per product)

### Dataset Setup & Directory Placement

Large datasets and image archives are excluded from Git via `.gitignore`. To enable local catalog recommendations, local product images, or notebook retraining:

1. Download `products-us.jsonl` and `images-us.tar` from the Hugging Face repository above (or via `huggingface_hub` / `datasets`).
2. Place `products-us.jsonl` inside `data/`:
   ```text
   data/
   ├── products-us.jsonl
   ├── cleaned/
   ├── processed/
   │   ├── furniture_catalog.parquet
   │   └── exchange_rates.json
   └── images/
       └── images-us/
           └── <product-images>.jpg
   ```
3. Extract the product images archive into `data/images/` (so images live under `data/images/images-us/`):
   ```bash
   mkdir -p data/images
   tar -xf images-us.tar -C data/images/
   ```
4. *(Optional)* Run notebooks `01` through `04` in `notebooks/` to regenerate `data/cleaned/`, `data/processed/`, and model artifacts.

### Dataset License & Attribution

- **Dataset Code & Scripts:** MIT License (`jeffreyszhou/ikea-us-products-2025`).
- **Product Data & Trademarks:** Product descriptions, titles, pricing, and images belong to **Inter IKEA Systems B.V. (IKEA)** and are provided **strictly for academic, research, and non-commercial use**. Consult IKEA's terms of service before any commercial use.

---

## Project Structure

```text
Roya01/
├── .env.example                    # Environment variable template (no secrets)
├── .gitignore                      # Excludes secrets, data/, caches, archive/, checkpoints
├── .vercelignore                   # Deployment exclusions
├── requirements.txt                # Root Python dependencies (-r backend/requirements.txt + dev/notebook tools)
├── vercel.json                     # Vercel routing (/api/* -> backend/index.py, /* -> frontend/)
├── assets/readme/                  # README interface screenshots
├── backend/
│   ├── app.py                      # Flask app factory & local server entrypoint
│   ├── index.py                    # WSGI entrypoint for Vercel/serverless
│   ├── requirements.txt            # Production backend & ML runtime dependencies
│   ├── api/                        # Flask Blueprints (health, design, furniture)
│   ├── core/                       # Centralized env config, exceptions, logging
│   ├── features/
│   │   ├── interior_design/        # Analysis, concept/fallback, prompt builder, image generation
│   │   └── furniture/              # Catalog, filters, price prediction, recommendations, AR/EN translations
│   ├── providers/                  # Gemini & Cloudflare Workers AI clients
│   ├── utils/                      # Image MIME/base64 validation helpers
│   └── tests/                      # Unit & integration test suite (74 non-live + 5 live tests)
├── docs/                           # Architecture, API, ML, and refactoring documentation
├── frontend/
│   ├── index.html                  # Bilingual SPA markup
│   ├── css/style.css               # Scoped styling (Home, Forms, Results, Furniture Estimator)
│   ├── js/                         # API client, SPA controller, Furniture Estimator logic
│   └── assets/                     # UI imagery, style cards, palettes, category visuals
├── models/
│   ├── furniture_price_prediction_ui/       # Active 24-feature CatBoost model (11.89 MB) + metrics
│   └── furniture_price_prediction_us_2025/  # Full-feature XGBoost benchmark + UI baseline
└── notebooks/                      # Furniture data prep, FE, training & UI-compatible notebooks (01–04)
```

---

## Installation & Setup

### Prerequisites
- **Python 3.10+** (verified on Python 3.13)
- Free API keys:
  - **Google Gemini API Key** ([Google AI Studio](https://aistudio.google.com/))
  - **Cloudflare Account ID & Workers AI API Token** ([Cloudflare Dashboard](https://dash.cloudflare.com/))

### Steps

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd Roya01

# 2. Create and activate a virtual environment
python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# macOS / Linux:
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env and set GEMINI_API_KEY, CLOUDFLARE_ACCOUNT_ID, and CLOUDFLARE_API_TOKEN
```

---

## Environment Variables

| Variable | Required | Default / Example | Description |
|---|---|---|---|
| `GEMINI_API_KEY` | For AI concept & vision | — | Google Gemini API key (falls back deterministically if unavailable) |
| `GEMINI_TEXT_MODEL` | No | `gemini-2.5-flash` | Gemini model for Stage 2 concept generation |
| `GEMINI_VISION_MODEL` | No | `gemini-2.5-flash` | Gemini model for Stage 1 reference image analysis |
| `CLOUDFLARE_ACCOUNT_ID` | For image generation | — | Cloudflare account ID for Workers AI |
| `CLOUDFLARE_API_TOKEN` | For image generation | — | Cloudflare API token with `Workers AI` permissions |
| `CLOUDFLARE_IMAGE_MODEL` | No | `@cf/black-forest-labs/flux-2-klein-9b` | Cloudflare FLUX.2 image model (`flux-2-dev` also supported) |
| `CLOUDFLARE_IMAGE_STEPS` | No | *(model default)* | Optional integer inference steps sent to Cloudflare |
| `FLASK_HOST` | No | `0.0.0.0` | Local server bind host |
| `FLASK_PORT` | No | `5000` | Local server port |
| `FLASK_DEBUG` | No | `0` | Flask debug mode (`1` to enable) |

---

## How to Run Locally

```bash
python backend/app.py
```

Open **`http://127.0.0.1:5000`** in your browser.
Health check endpoint: **`http://127.0.0.1:5000/api/health`** (`{"status": "ok"}`).

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serves the frontend SPA (`frontend/index.html`) |
| `GET` | `/api/health` | Health check (`{"status": "ok"}`) |
| `POST` | `/api/generate-design` | Runs the 3-stage interior design pipeline (analysis -> concept -> image) |
| `GET` | `/furniture/categories` | Lists the 12 furniture categories (`?lang=ar\|en`) |
| `GET` | `/furniture/filters` | Returns cascading filters for a category (`?category=...&lang=ar\|en`) |
| `POST` | `/furniture/predict` | Predicts furniture price in EGP from user specs |
| `POST` | `/furniture/recommend` | Returns paginated catalog recommendations (`limit`, `offset`, `sort_by`) |
| `GET` | `/furniture/images/<filename>` | Safely serves local IKEA product images from `data/images/images-us/` |

See [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md) for full request/response schemas.

---

## Testing & Validation

Run the safe offline unit and integration test suite (no external AI quota consumed):

```bash
python -m pytest backend/tests -v -k "not live"
```

- **Verified Result:** `74 passed, 5 deselected` (covering request validation, prompt building, Arabic-to-English translations, Cloudflare multipart payload & error routing, Gemini fallback behavior, furniture ML predictions, and catalog recommendations).
- **Live API Tests (`5` tests in `backend/tests/test_cloudflare_service.py`):** Excluded by `-k "not live"` to avoid consuming free Cloudflare Neurons (`10,000/day`). Run manually with `python -m pytest backend/tests/test_cloudflare_service.py -k "live"` when quota is available (flows 2–4+ also require `ROEYA_TEST_SPACE_PHOTO`, `ROEYA_TEST_STYLE_REF`, and `ROEYA_TEST_BRAND_LOGO` base64 data URIs).

---

## Current Limitations

- **Free API Quotas:** Cloudflare Workers AI free tier is capped at `10,000 Neurons/day` (resetting at `00:00 UTC`), and Google Gemini free tier can return `503 UNAVAILABLE` or `504 DEADLINE_EXCEEDED` under high demand (handled gracefully via fallback).
- **Local Dataset Requirement:** Furniture catalog filtering, recommendations, and product images require `data/processed/furniture_catalog.parquet` and `data/images/images-us/` to be downloaded/placed locally because `data/` is excluded from Git.
- **No User Accounts / Persistence:** Projects and generated results exist in the active browser session and can be exported via Print-to-PDF or image download.

---

## Future Improvements

- Add database persistence for saved client projects, design history, and side-by-side version comparison.
- Support direct PDF report generation on the backend in addition to browser Print-to-PDF.
- Bundle or host product catalog metadata/images via object storage (e.g., S3/R2) for zero-setup cloud deployment.

---

## Additional Documentation

- [System Architecture](docs/ARCHITECTURE.md)
- [API Documentation](docs/API_DOCUMENTATION.md)
- [Furniture ML & Recommendation Guide](docs/FURNITURE_ML_README.md)
