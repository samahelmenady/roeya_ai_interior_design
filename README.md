

https://github.com/user-attachments/assets/aa13a94c-b818-49ba-95a7-b7ea45352a65



https://github.com/user-attachments/assets/71f0f359-7eec-439c-bca0-e6211f78bc6d

# ROAYE | رؤية

Bilingual (English LTR / Arabic RTL) AI interior design and furniture intelligence platform combining multimodal generative design, machine learning price estimation in EGP, and deep learning visual furniture search.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=flat-square)](https://flask.palletsprojects.com/)
[![CatBoost](https://img.shields.io/badge/ML-CatBoost%20%7C%20XGBoost-FFCC00?style=flat-square)](https://catboost.ai/)
[![TensorFlow](https://img.shields.io/badge/DL-TensorFlow%20%2F%20TFLite-FF6F00?style=flat-square)](https://www.tensorflow.org/)
[![Gemini](https://img.shields.io/badge/GenAI-Gemini%202.5%20%7C%20OpenRouter-4285F4?style=flat-square)](https://ai.google.dev/)

## Video Demo

<!-- Project demo video will be

https://github.com/user-attachments/assets/f2cc9186-c1bf-4f5c-9871-90ccaca10f19

 added here. -->

## Project Overview

Interior designers and homeowners often struggle to translate fragmented spatial constraints, style preferences, and budget targets into cohesive concepts while sourcing matching furniture. ROAYE addresses this by unifying a three-stage generative interior design studio with data-driven furniture pricing and visual retrieval in one bilingual web application. Google Gemini 2.5 Flash analyzes uploaded room photos and produces structured design specifications, while OpenRouter (`bytedance-seed/seedream-5-0-flash`) renders architectural visuals. For sourcing, a CatBoost regression pipeline estimates furniture prices in EGP from structured specifications, and a TensorFlow Lite dual-backbone ensemble classifies uploaded furniture photos and retrieves visually similar items from a 30,418-product catalog.

## Project Highlights

- **Three-Stage Multimodal GenAI Pipeline:** External AI orchestration combining Google Gemini 2.5 Flash (room photo analysis + structured JSON concept generation with deterministic offline fallback) and OpenRouter (`bytedance-seed/seedream-5-0-flash`) architectural rendering.
- **Catalog & Grouping:** `30,418` processed furniture products grouped into `6,282` unique product groups across `12` UI categories.
- **Visual Dataset & Search Index:** `10,289` labeled images across `9` merged classification classes, and `27,757` catalog products indexed with `512`-dimensional `float16` embeddings.
- **Integrated Price Prediction Model:** `0.8241` R² (`MAE = 4,321.56 EGP`) on the independent holdout set (`n = 3,737`) using the 24-feature CatBoost UI pipeline.
- **Offline Price Benchmark:** `0.8690` R² (`MAE = 3,984.38 EGP`) on the held-out test set (`n = 6,264`) using the full-feature TF-IDF XGBoost benchmark.
- **Integrated Visual Search Ensemble:** `75.8%` test accuracy and `0.734` macro F1 (`n = 1,307`) for the MobileNetV2 + EfficientNetV2B0 TFLite ensemble.
- **Verified Backend Reliability:** `102` passing offline backend tests (`pytest`) covering schema validation, translations, fallback behavior, and ML/DL inference contracts.

## Core Features

| Feature | Description | Technology / Approach |
|---------|-------------|-----------------------|
| AI Interior Design Studio | Collects project type (residential, commercial, administrative, hospitality), dimensions, style, palette, and optional photos to generate a structured concept and photorealistic render, with standalone image regeneration. | 3-stage pipeline: Gemini 2.5 Flash (Vision + JSON), deterministic offline fallback, OpenRouter (`seedream-5-0-flash`) |
| Furniture Price Prediction | Estimates furniture price in EGP (`1 USD = 54.50 EGP`) from 12-category cascading specifications, numeric dimensions, and structural counts with server-side bounds validation. | `CatBoost_d8_i900_24_UI_features` (`joblib` pipeline) |
| Spec-Based Recommendations | Matches predicted price and user specifications against the local catalog, prioritizing structural/material fit before price closeness with pagination. | Weighted spec-scoring + Pandas filtering over `furniture_catalog.parquet` |
| Visual Furniture Search | Accepts JPG, PNG, or WebP uploads (`<= 10 MB`), classifies into 9 furniture classes, rejects non-furniture/low-confidence images (`HTTP 422`), and retrieves similar products. | TFLite (`model_search.tflite`) + `512`-d `TruncatedSVD` cosine similarity (`catalog_embeddings.npz`) |
| Product Details & Planner | Displays grouped product variants, multi-angle studio galleries, material/care specs, and a persistent navbar Furniture Planner tracking estimated vs. actual EGP budgets. | Vanilla JS SPA, deterministic product grouping, local asset serving |
| Bilingual Interface | Instant switching between English (LTR) and Arabic (RTL) across forms, category filters, and API payloads. | Frontend i18n dictionaries + backend translation layer |

## System Architecture

ROAYE follows a decoupled client-server architecture. The Flask backend serves the bilingual Single-Page Application (SPA) and routes `/api/*` and `/furniture/*` endpoints to dedicated feature services.

```mermaid
flowchart LR
    UI["Bilingual SPA (HTML/CSS/JS)"] --> API["Flask API Layer (design, furniture, health)"]

    API --> ID["Interior Design Service"]
    API --> FP["Price Prediction Service"]
    API --> FR["Recommendation & Catalog Service"]
    API --> VS["Visual Search Service"]

    ID -->|Stage 1 & 2| Gemini["Google Gemini 2.5 Flash"]
    ID -->|Stage 3| OR["OpenRouter (seedream-5-0-flash)"]

    FP --> CB["CatBoost UI Model (.joblib)"]
    VS --> TFL["TFLite Ensemble (model_search.tflite)"]
    VS --> EMB["Visual Index (catalog_embeddings.npz)"]
    FR --> CAT["Catalog Parquet (30,418 items)"]
    CAT --> IMG["Local Product Images"]
```

**End-to-End Data Flow:**
1. **Design Generation (`POST /api/generate-design`):** Validates and normalizes the form payload, compresses any uploaded `spacePhoto` (max `1024px` JPEG) for Gemini Vision analysis, calls Gemini Text for a structured JSON concept (falling back deterministically if unavailable), and forwards the prompt plus reference images (`spacePhoto`, `brandLogo`, palette image) to OpenRouter for rendering.
2. **Price & Recommendation (`POST /furniture/predict`, `POST /furniture/recommend`):** Validates category-specific inputs, resolves catalog hierarchy defaults, predicts EGP price via the CatBoost pipeline, and ranks matching catalog groups.
3. **Visual Search (`POST /furniture/visual-search`):** Decodes and resizes the uploaded image (`160x160` RGB), runs TFLite inference to obtain 9-class probabilities and a `512`-d embedding, filters out non-furniture inputs below confidence/similarity thresholds, and ranks catalog matches by cosine similarity plus class probability boost.

## Machine Learning & Deep Learning

The repository separates **models trained in-house** (tabular price regressors and transfer-learning vision classifiers) from **external generative APIs** (Gemini and OpenRouter). Among the trained models, only the **24-feature CatBoost UI model** and the **TFLite Dual-Branch Visual Search Ensemble** are integrated into the production backend; the 16-feature full-text XGBoost model and modular 3-phase CPU benchmark models serve as offline research benchmarks.

### Datasets

| Dataset | Task | Original Size | Final Size | Features / Classes | Source |
|---------|------|---------------|------------|--------------------|--------|
| IKEA US Products 2025 (Full Benchmark) | Price Regression (EGP) | 30,511 records | 30,418 records (93 non-furniture removed; 0 duplicate IDs; 100%-empty `style` column dropped) | 16 raw features (457 after TF-IDF/encoding); Train `24,154` (79.4%) / Test `6,264` (20.6%) | [Hugging Face](https://huggingface.co/datasets/jeffreyszhou/ikea-us-products-2025) |
| IKEA US Products 2025 (UI-Compatible) | Production Price Regression (EGP) | 30,418 cleaned records | 30,418 records | 24 UI features (28 schema columns); `dev_train = 20,417`, `indep_holdout = 3,737`, `dev_benchmark = 6,264` | Derived from [IKEA US 2025](https://huggingface.co/datasets/jeffreyszhou/ikea-us-products-2025) |
| IKEA US Products 2025 (Modular ML) | 3-Phase CPU Regression Benchmark | 30,418 cleaned records | 30,418 records (6,284 product groups) | 34 engineered features (21 numerical, 13 categorical); Dev `24,154` (5,027 groups) / Holdout `6,264` (1,257 groups) | Derived from [IKEA US 2025](https://huggingface.co/datasets/jeffreyszhou/ikea-us-products-2025) |
| IKEA US Product Images | Image Classification (9 classes) | 27,757 UI-mapped product rows | 10,289 cleaned images (spare parts removed, capped at 80/range and 2,000/category) | 9 merged classes (`160x160x3` RGB); Train `7,755` / Val `1,227` / Test `1,307` (7-fold stratified group split); training augmentation (flip, rotation, zoom, contrast) | [Hugging Face](https://huggingface.co/datasets/jeffreyszhou/ikea-us-products-2025) |
| Visual Search Catalog Index | Image Retrieval | 30,418 catalog products | 27,757 indexed products | `512`-d `float16` embeddings (`TruncatedSVD` over `2,560`-d concatenated GAP features) | `pipeline/build_visual_search_index.py` |

### Model Performance

#### 1. Production UI Price Prediction (`notebooks/04_ui_compatible_model.ipynb`)

Evaluated using 5-fold `GroupKFold` on `dev_train` (`20,417` rows) during model selection, and final evaluation on an independent holdout (`n = 3,737`) and development benchmark (`n = 6,264`). Prices are in EGP (`1 USD = 54.50 EGP`).

| Model | Evaluation Split | MAE (EGP) | RMSE (EGP) | R² |
|-------|------------------|-----------|------------|----|
| Ablation 1: Baseline 12 feats (XGB + GroupTE) | 5-Fold Group CV (`dev_train`) | 6,137.05 | 10,846.19 | 0.7079 |
| Ablation 2: +Hierarchy/Mats/Finish (XGB + GroupTE) | 5-Fold Group CV (`dev_train`) | 5,259.83 | 9,475.25 | 0.7774 |
| RandomForest + GroupTE (24 UI feats) | 5-Fold Group CV (`dev_train`) | 4,872.80 | 8,785.47 | 0.8074 |
| LightGBM + GroupTE (24 UI feats) | 5-Fold Group CV (`dev_train`) | 4,784.59 | 8,783.44 | 0.8079 |
| Stacking + GroupTE (XGB+LGBM+RF -> Ridge) | 5-Fold Group CV (`dev_train`) | 4,761.00 | 8,518.66 | 0.8184 |
| XGBoost + GroupTE (24 UI feats) | 5-Fold Group CV (`dev_train`) | 4,653.03 | 8,474.72 | 0.8204 |
| CatBoost_d8_i600 (24 UI feats) | 5-Fold Group CV (`dev_train`) | 4,584.43 | 8,692.06 | 0.8105 |
| **CatBoost_d8_i900_24_UI_features (Active Production)** | **Independent Holdout (`n = 3,737`)** | **4,321.56** | **8,853.18** | **0.8241** |
| CatBoost_d8_i900_24_UI_features (Active Production) | Dev Benchmark (`n = 6,264`) | 4,873.74 | 9,767.64 | 0.8192 |

**Selection Rationale:** `CatBoost_d8_i900_24_UI_features` achieved the lowest CV MAE (`4,584.43 EGP`) among single-model candidates without target-encoding complexity in production, generalizing to `R² = 0.8241` on the independent holdout set.

#### 2. Full-Feature Offline Benchmark (`notebooks/03_model_training.ipynb`)

Evaluated across 12 models using 5-fold `GroupKFold` (`n = 24,154`) with TF-IDF text features (`457` processed features), followed by held-out test evaluation (`n = 6,264`).

| Model | Evaluation Split | MAE (EGP) | RMSE (EGP) | R² |
|-------|------------------|-----------|------------|----|
| Linear Regression | 5-Fold Group CV | 5,720.00 | 9,024.89 | 0.7975 |
| Ridge Regression | 5-Fold Group CV | 5,411.37 | 8,774.22 | 0.8091 |
| Random Forest | 5-Fold Group CV | 3,919.64 | 7,063.99 | 0.8767 |
| Voting Regressor | 5-Fold Group CV | 3,980.78 | 6,915.80 | 0.8817 |
| Stacking Regressor | 5-Fold Group CV | 3,774.01 | 6,691.43 | 0.8896 |
| **XGBoost** | **5-Fold Group CV** | **3,724.02** | **6,668.95** | **0.8906** |
| **XGBoost (Final Test)** | **Held-Out Test (`n = 6,264`)** | **3,984.38** | **8,312.19** | **0.8690** |

#### 3. Modular 3-Phase CPU Benchmark (`notebooks_ml/01` – `03`)

Evaluated on an independent group-safe holdout set (`n = 6,264`, 1,257 groups; zero group overlap with `dev_split`).

| Model | Evaluation Split | MAE (EGP) | RMSE (EGP) | R² |
|-------|------------------|-----------|------------|----|
| XGBoost | Held-Out Test (`n = 6,264`) | 6,325.00 | 14,927.55 | 0.5776 |
| AdaBoost | Held-Out Test (`n = 6,264`) | 8,829.53 | 12,900.55 | 0.6846 |
| GradientBoosting | Held-Out Test (`n = 6,264`) | 6,312.82 | 11,310.74 | 0.7575 |
| CatBoost (`CatBoost_Opt2`) | Held-Out Test (`n = 6,264`) | 5,070.82 | 10,034.17 | 0.8092 |
| Stacking (CatBoost + GBR -> Ridge) | Held-Out Test (`n = 6,264`) | 5,123.98 | 9,894.42 | 0.8144 |
| **CatBoost (Original)** | **Held-Out Test (`n = 6,264`)** | **5,053.45** | **9,860.91** | **0.8157** |

#### 4. Deep Learning Visual Furniture Classification (`notebook_dl/Notebook_DL.ipynb`)

Transfer learning on `160x160x3` RGB images (two-stage training: frozen head then partial unfreezing: last 40/154 layers for MobileNetV2, last 60/270 layers for EfficientNetV2B0).

| Model | Parameters | Val Accuracy (`n = 1,227`) | Test Accuracy (`n = 1,307`) | Macro F1 (Test) | Weighted F1 (Test) |
|-------|------------|----------------------------|-----------------------------|-----------------|--------------------|
| MobileNetV2 | 2,269,513 | 0.721 | 0.727 | — | — |
| EfficientNetV2B0 | 5,930,841 | 0.751 | 0.735 | — | — |
| **Averaged Ensemble (Active Production)** | **8,200,354** | **0.753** | **0.758** | **0.734** | **0.757** |

**Selection Rationale:** Averaging the MobileNetV2 and EfficientNetV2B0 probability vectors improved held-out test accuracy to `75.8%` (`+2.3%` over EfficientNetV2B0 alone), and applying a `0.50` confidence threshold raised validation accuracy on accepted predictions to `79.1%` (covering `88.7%` of inputs).

### Notebook Overview

| Notebook | Objective | Approach | Key Result |
|----------|-----------|----------|------------|
| [01_furniture_data_preparation.ipynb](notebooks/01_furniture_data_preparation.ipynb) | Clean raw IKEA US 2025 JSONL data | Drop empty `style`, filter 93 non-furniture rows | 30,418 clean records across 22 top categories |
| [02_feature_engineering.ipynb](notebooks/02_feature_engineering.ipynb) | Engineer features & group-safe split | EGP conversion (`54.50`), TF-IDF, `GroupShuffleSplit` | 457 features; `24,154` train / `6,264` test (0 overlap) |
| [03_model_training.ipynb](notebooks/03_model_training.ipynb) | Benchmark 12 full-feature regressors | 5-fold `GroupKFold` CV + test evaluation | XGBoost best: `R² = 0.8690`, `MAE = 3,984.38 EGP` |
| [04_ui_compatible_model.ipynb](notebooks/04_ui_compatible_model.ipynb) | Train UI-compatible production price model | Feature ablation on 24 UI specs + CatBoost | Active model: `R² = 0.8241`, `MAE = 4,321.56 EGP` |
| [01_data_preparation.ipynb](notebooks_ml/01_data_preparation.ipynb) | Modular Phase 1 ML baselines | 34 UI features, 5-fold Group CV baselines | Ridge `R² = 0.8066`, RF `MAE = 5,005.72 EGP` |
| [02_advanced_model_training.ipynb](notebooks_ml/02_advanced_model_training.ipynb) | Modular Phase 2 boosting & stacking | CPU Group CV for 4 boosters + Ridge meta | CatBoost CV `R² = 0.8356`, `MAE = 4,293.56 EGP` |
| [03_optimization_evaluation.ipynb](notebooks_ml/03_optimization_evaluation.ipynb) | Phase 3 tuning & holdout benchmark | CatBoost tuning + independent holdout eval | CatBoost Original holdout `R² = 0.8157` |
| [Notebook_DL.ipynb](notebook_dl/Notebook_DL.ipynb) | Train 9-class furniture image classifier | 7-fold group split, MobileNetV2 + EfficientNetV2B0 | Ensemble `75.8%` test accuracy (`n = 1,307`) |

## Generative AI & AI Integrations

- **Stage 1 — Vision Enrichment (`backend/features/interior_design/image_analysis.py`):** Compresses uploaded `spacePhoto` images to max `1024px` JPEG and queries `gemini-2.5-flash` via `google-genai` to extract `detected_room_type`, `space_condition`, and architectural preservation `space_notes`. Non-fatal if API key is missing.
- **Stage 2 — Structured Concept Generation (`backend/features/interior_design/concept_service.py`):** Normalizes bilingual/camelCase form payloads, resolves conflicting preferences, and calls `gemini-2.5-flash` with `response_mime_type="application/json"` and retry backoff. If `GEMINI_API_KEY` is unset or Gemini returns transient/JSON errors, `build_fallback_design_concept` generates a deterministic structured concept offline.
- **Stage 3 — Multimodal Rendering (`backend/providers/openrouter_provider.py`):** Constructs an architectural prompt (`build_structured_image_prompt`, capped at 2,000 chars) and sends `spacePhoto`, `brandLogo`, and selected color palette references via `input_references` to OpenRouter (`bytedance-seed/seedream-5-0-flash` at `1K`, `4:3`, `png`). Typed exceptions map HTTP `401/402/429/5xx` and timeouts cleanly, and `/api/regenerate-image` retries rendering without re-running Gemini. *(Note: `cloudflare_provider.py` and Pollinations helpers remain in the codebase for reference/dev use only and are not wired into active routing.)*

## Technology Stack

| Category | Technologies |
|----------|--------------|
| Frontend | HTML5, CSS3, Vanilla JavaScript (ES2020), Bilingual LTR/RTL i18n |
| Backend | Python 3.10+, Flask 3.1, Flask-CORS, Gunicorn/WSGI (Vercel-ready) |
| Machine Learning | CatBoost, XGBoost, LightGBM, Scikit-learn, Joblib |
| Deep Learning | TensorFlow / Keras, TFLite (`ai-edge-litert` / `tf.lite`), MobileNetV2, EfficientNetV2B0 |
| Generative AI | Google GenAI SDK (`gemini-2.5-flash`), OpenRouter Images API (`bytedance-seed/seedream-5-0-flash`) |
| Data Processing | Pandas, NumPy, PyArrow (Parquet), Pillow |
| Database & Storage | Local Parquet (`furniture_catalog.parquet`), Compressed NumPy (`catalog_embeddings.npz`), JSON metadata |
| Tools & Infrastructure | Pytest, Jupyter Notebooks, python-dotenv, Vercel (`vercel.json`) |

## Project Structure

```text
Roya01/
├── backend/
│   ├── app.py                          # Flask app factory and static SPA serving
│   ├── index.py                        # Vercel serverless WSGI entrypoint
│   ├── api/                            # design_routes.py, furniture_routes.py, health_routes.py
│   ├── core/                           # Environment config, typed exceptions, logging
│   ├── features/
│   │   ├── interior_design/            # 3-stage design pipeline, schema, prompt builder
│   │   └── furniture/                  # Catalog, grouping, CatBoost predictor, recommender, TFLite search, i18n
│   ├── providers/                      # gemini_provider.py, openrouter_provider.py, cloudflare_provider.py
│   ├── utils/                          # Image validation and magic-byte/MIME checks
│   └── tests/                          # Unit and integration tests (102 offline tests)
├── frontend/                           # Bilingual SPA (index.html, css/, js/, assets/)
├── models/
│   ├── furniture_price_prediction_ui/  # Active 24-feature CatBoost model & metrics
│   └── furniture_price_prediction_us_2025/ # 16-feature XGBoost benchmark & metrics
├── notebooks/                          # Core ML prep, feature engineering, training & UI model (01–04)
├── notebooks_ml/                       # Modular 3-phase CPU ML benchmark & saved artifacts
├── notebook_dl/                        # 9-class transfer-learning DL notebook (Notebook_DL.ipynb)
├── output_dl/                          # Exported Keras/TFLite models, class_names.json, catalog_embeddings.npz
├── pipeline/                           # Catalog builder, visual search index builder & training scripts
├── data/                               # Raw JSONL, cleaned/processed Parquet, local product images
├── .env.example                        # Environment variable template
├── requirements.txt                    # Project dependencies
└── vercel.json                         # Vercel routing configuration
```

## Getting Started

### Prerequisites

- Python 3.10+
- Optional for local visual search: `Pillow` and `ai-edge-litert` (or `tensorflow`)

### Installation

```bash
git clone https://github.com/samahelmenady/roeya_ai_interior_design.git
cd roeya_ai_interior_design
python -m venv .venv
# Windows (PowerShell): .venv\Scripts\Activate.ps1
# macOS / Linux:        source .venv/bin/activate
pip install -r requirements.txt
```

### Environment Variables

Copy `.env.example` to `.env` (or `backend/.env`) and set your keys:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY_HERE
GEMINI_TEXT_MODEL=gemini-2.5-flash
GEMINI_VISION_MODEL=gemini-2.5-flash

OPENROUTER_API_KEY=YOUR_OPENROUTER_API_KEY_HERE
OPENROUTER_IMAGE_MODEL=bytedance-seed/seedream-5-0-flash
OPENROUTER_IMAGE_RESOLUTION=1K
OPENROUTER_IMAGE_ASPECT_RATIO=4:3
OPENROUTER_IMAGE_OUTPUT_FORMAT=png

FLASK_HOST=0.0.0.0
FLASK_PORT=5000
FLASK_DEBUG=0
```

### Data & Model Artifacts (Optional Rebuild)

Prebuilt artifacts (`models/`, `data/processed/`, `output_dl/`) are loaded directly at runtime. If setting up from raw cleaned data:

```bash
python pipeline/build_furniture_catalog.py
python pipeline/build_visual_search_index.py
```

### Run the Application

```bash
python backend/app.py
```

Access the application at `http://127.0.0.1:5000` (health check: `GET /api/health`).

### Run Tests

```bash
python -m pytest backend/tests -k "not live" -q
```

## Engineering Challenges & Solutions

| Challenge | Implemented Solution |
|-----------|----------------------|
| Product variant leakage in train/test splits | Grouped records by product name/range (`GroupShuffleSplit` and `GroupKFold`) so variants of the same product never span training and evaluation splits (`0` group overlap). |
| Gap between offline text features and UI inputs | Trained a dedicated 24-feature CatBoost pipeline (`notebooks/04_ui_compatible_model.ipynb`) restricted to structured dropdowns and dimensions selectable in the UI, retaining `R² = 0.8241` without free-text descriptions. |
| Visual confusion across 12 granular categories & spare parts | Filtered out spare parts (doors, legs, handles), capped per-range counts, and merged overlapping classes into 9 distinct visual classes (`Notebook_DL.ipynb`), improving ensemble accuracy to `75.8%`. |
| Heavy Keras ensemble latency on CPU inference | Extracted L2-normalized penultimate embeddings, compressed `2,560`-d vectors to `512`-d via `TruncatedSVD`, and exported `model_search.tflite` + `float16` `catalog_embeddings.npz` for thread-safe CPU search. |
| External AI API outages and quota limits | Implemented deterministic offline design concept fallback when Gemini is unavailable, typed OpenRouter error mapping, and `/api/regenerate-image` to retry rendering without re-running Gemini. |

## Limitations & Future Improvements

- **Static Exchange Rate:** Price predictions convert USD to EGP using a fixed rate (`54.50 EGP/USD` in `data/processed/exchange_rates.json`) rather than live FX feeds.
- **US-Market Catalog Bias:** Pricing and imagery reflect the July 2025 IKEA US snapshot, which may differ from local Egyptian market availability and pricing.
- **Class Imbalance in Visual Search:** Minority classes such as `kids_furniture` (`45.0%` F1) and `tables_chairs_outdoor` (`63.0%` F1) lag behind `sofas_armchairs` (`90.1%` F1), leaving room for targeted hard-negative mining or fine-tuning.
- **Vercel Deployment Size Constraints:** Large local assets (`output_dl/*.tflite`, `catalog_embeddings.npz`, `data/images/`) exceed serverless bundle limits and require external object storage or a dedicated ML container for full cloud deployment.

## Author

**Samah Elmenady**  
Generative AI Engineer

[LinkedIn](https://www.linkedin.com/in/samah-elmenady-9937182a2) | [GitHub](https://github.com/samahelmenady) | [Portfolio](https://samahelmenady.vercel.app/) | [Email](mailto:samahelmenady@gmail.com)
