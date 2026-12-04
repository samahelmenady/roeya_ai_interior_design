# ROEYA System Architecture

## Overview

ROEYA (`Roya01`) is an AI-powered Interior Design & Furniture Price Estimation web platform built with a Flask backend, a modular vanilla HTML/CSS/JavaScript frontend, and a CatBoost-based Machine Learning pipeline trained on the IKEA US 2025 dataset.

## Modular Directory Structure

```text
Roya01/
├── backend/
│   ├── app.py                              # Flask application factory & entrypoint
│   ├── index.py                            # Vercel WSGI entrypoint
│   ├── core/
│   │   ├── config.py                       # Centralized .env & path resolution
│   │   ├── exceptions.py                   # Typed AI provider exceptions
│   │   └── logging.py                      # Unified logging configuration
│   ├── api/
│   │   ├── health_routes.py                # GET /, GET /api/health
│   │   ├── design_routes.py                # POST /api/generate-design
│   │   └── furniture_routes.py             # /furniture/* routes
│   ├── features/
│   │   ├── interior_design/
│   │   │   ├── service.py                  # 3-stage design pipeline orchestrator
│   │   │   ├── schema.py                   # Request validation & conflict resolution
│   │   │   ├── prompt_builder.py           # Structured prompt builder & Arabic translation
│   │   │   ├── image_analysis.py           # Gemini Vision room/style analysis
│   │   │   ├── concept_service.py          # Gemini JSON concept & fallback builder
│   │   │   └── image_generation.py         # Image generation router (Cloudflare)
│   │   └── furniture/
│   │       ├── catalog_service.py          # IKEA US 2025 catalog & dynamic filters
│   │       ├── prediction_service.py       # CatBoost UI model price inference
│   │       ├── recommendation_service.py   # Content-based furniture recommendations
│   │       └── translations.py             # Arabic/English furniture label translations
│   ├── providers/
│   │   ├── gemini_provider.py              # Google Gemini SDK wrapper
│   │   └── cloudflare_provider.py          # Cloudflare Workers AI REST client
│   ├── utils/
│   │   └── image_utils.py                  # Shared base64 data URI & MIME validation
│   └── tests/                              # Unit & API integration tests
├── frontend/
│   ├── index.html                          # Main SPA shell (EN/AR)
│   ├── css/style.css                       # Stylesheet
│   ├── js/
│   │   ├── api.js                          # Shared fetch/error wrapper
│   │   ├── app.js                          # Core UI, i18n, & interior design flow
│   │   └── furniture_estimator.js          # Furniture price estimator & recommendations
│   └── assets/                             # Icons, style previews, color palettes
├── notebooks/                      # [PROTECTED] Data prep, FE & model training notebooks
├── data/                      # [PROTECTED] Raw, cleaned, processed data & images
├── models/
│   ├── furniture_price_prediction_ui/      # [ACTIVE + PROTECTED DEP] Production CatBoost pipeline
│   └── furniture_price_prediction_us_2025/ # [PROTECTED] Full 2025 benchmark model artifacts
├── pipeline/                               # Vision classifier study pipeline
├── configs/                                # Training YAML configurations
├── docs/                                   # Project & API documentation
└── archive/                                # Legacy files preserved under zero-deletion policy
```

## Request Flows

### 1. Interior Design Generation (`POST /api/generate-design`)
1. `api/design_routes.py` validates JSON request and delegates to `features/interior_design/service.py`.
2. `schema.py` normalizes fields, resolves preference conflicts, and checks required fields.
3. **Stage 1 (`image_analysis.py`):** If `spacePhoto` or `styleReference` are uploaded, Gemini Vision extracts plain-text room/style signals.
4. **Stage 2 (`concept_service.py`):** Gemini generates a structured JSON design concept (with automatic deterministic fallback if Gemini is unavailable or returns invalid JSON).
5. **Stage 3 (`image_generation.py` -> `cloudflare_provider.py`):** Builds a structured prompt and sends `multipart/form-data` (including uploaded reference images `input_image_0..2`) to Cloudflare Workers AI.

### 2. Furniture Price Estimation & Recommendation (`/furniture/*`)
1. `catalog_service.py` loads `data/processed/furniture_catalog.parquet` to populate 12 categories and dynamic cascading filters.
2. `prediction_service.py` loads `models/furniture_price_prediction_ui/best_model.joblib` (24-feature CatBoost pipeline) and outputs predicted price in EGP.
3. `recommendation_service.py` scores catalog items by specification match and price proximity, returning local image URLs served via `/furniture/images/<path>`.
