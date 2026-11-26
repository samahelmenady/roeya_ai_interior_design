# ROEYA | رؤيــة — Complete Project Architecture & Current State

> **Purpose of this document:** Single-source technical brief covering the **project idea**, **ML/DL notebooks pipeline**, **backend**, and **frontend** as they exist today, prepared for reviewing proposed improvements and next-stage modifications.

---

## 1. Project Idea & Goals

- **Name:** ROEYA (رؤيــة) — *AI Interior Design Assistant for Creative Professionals*
- **Target Users:** Interior designers, decor engineers, architects, design students, and freelance designers.
- **Problem:** Interior designers spend excessive time gathering scattered client requirements, interpreting vague style descriptions, and building initial visual directions from scratch.
- **Solution:** A bilingual (**English / Arabic**) web application backed by an AI pipeline that collects structured project details + optional reference images (`spacePhoto`, `styleReference`, `brandLogo`), analyzes them, and generates:
  1. A structured **Design Concept** (design brief, concept summary, style direction, mood, color palette with HEX codes, materials, furniture, lighting, and layout suggestions).
  2. An engineered **Image Generation Prompt** + **Negative Prompt**.
  3. A **Photorealistic Interior Render** returned in the same API response.
- **Design Philosophy:** Supports and speeds up the designer's workflow rather than replacing the designer.

---

## 2. Dataset & Legacy Baseline (Context)

- **Source Dataset:** Kaggle `stepanyarullin/interior-design-styles` — **19 interior design classes**:
  `asian`, `coastal`, `contemporary`, `craftsman`, `eclectic`, `farmhouse`, `french-country`, `industrial`, `mediterranean`, `mid-century-modern`, `modern`, `rustic`, `scandinavian`, `shabby-chic-style`, `southwestern`, `traditional`, `transitional`, `tropical`, `victorian`.
- **Cleaned Leak-Free Dataset (`data/cleaned_data/`, excluded from git via `.gitignore`):**
  - Cleaned from 18,605 raw images → **18,161** verified images (444 exact/conflicting duplicates removed; 0 cross-split MD5/pixel-hash overlap).
  - Stratified split (70 / 15 / 15): **12,715 train / 2,720 val / 2,726 test**.
- **Legacy Keras Models (`models/` — to be superseded by HF model):**
  - `EfficientNet-B0` (`models/best_model.keras`): `val_accuracy = 32.32%`, `test_accuracy = 0.0%` (class-order bug).
  - `EfficientNet-B3` (`models/experiments/Exp_B3_DeepHead_LabelSmooth_best.keras`): `val_accuracy = 85.66%` (on uncleaned/leaked split) vs **`test_accuracy = 35.99%`**, `macro_f1 = 0.3632`, training time `1220.6 min`.

---

## 3. Current Notebooks Pipeline (`notebooks/`) — PyTorch + Hugging Face + Colab

Designed to be pushed via GitHub, trained/fine-tuned on **Google Colab GPU**, persisted to Google Drive (`MyDrive/Roeya`) or Hugging Face Hub, and evaluated end-to-end:

### 3.1 `notebooks/01_Data_Exploration_and_Preprocessing.ipynb`
- Auto-detects **Google Colab** vs **local** environment and mounts Google Drive when on Colab.
- **Check-and-Skip Data Loader:**
  - Checks if `cleaned_data/` (`train`, `val`, `test`) already exists locally, on Colab SSD (`/content/Roeya_data/cleaned_data`), or on Google Drive (`cleaned_data` or `cleaned_data.zip`) → skips downloading if found.
  - Otherwise downloads `stepanyarullin/interior-design-styles` via `kagglehub`, validates `test_labels.csv`, deduplicates by EXIF-normalized RGB pixel hash, performs deterministic stratified `70/15/15` split (`seed=42`), and caches `cleaned_data.zip` to Drive.
- Runs full MD5 cross-split leakage & image-decode audit, class distribution plots, 19-class sample grid, image dimension/brightness stats, PyTorch augmentation preview, and saves `models/data_audit_summary.json`.

### 3.2 `notebooks/02_Train_HF_Vision_Model.ipynb`
- **Model:** Pretrained Hugging Face Vision Transformer via `AutoModelForImageClassification` & `AutoImageProcessor`, defaulting to **`google/siglip-base-patch16-224`** (switchable to `siglip-base-patch16-384`, `siglip2-base-patch16-224`, or `facebook/convnextv2-base-22k-224`).
- **Two-Phase Fine-Tuning (PyTorch + AMP `fp16` + Label Smoothing `0.1`):**
  - **Phase 1 (3 epochs):** Freeze vision backbone; train 19-class linear head (`lr = 5e-4`, Cosine warmup).
  - **Phase 2 (up to 10 epochs):** Full unfreeze with differential learning rates (`2e-5` backbone, `1e-4` head), gradient clipping (`1.0`), and early stopping (`patience = 4`) tracking `val_macro_f1`.
- **Outputs:** Saves best checkpoint + processor to `models/hf_style_classifier/`, logs training curves (`models/hf_training_history.png`, `models/hf_training_history.csv`, `models/hf_training_summary.json`), backs up to Google Drive, and supports optional `push_to_hub`.

### 3.3 `notebooks/03_Image_Recognition_and_Generation_Pipeline.ipynb`
- **Step 1 — Style Classification:** Runs the fine-tuned `models/hf_style_classifier/` to get Top-3 predicted interior styles and confidence scores.
- **Step 2 — Visual Scene Recognition:**
  - Zero-shot **SigLIP (`google/siglip-base-patch16-224`)** ranks room type (8 candidates), dominant materials (10 candidates), and lighting atmosphere (4 candidates).
  - **BLIP (`Salesforce/blip-image-captioning-large`)** generates a natural-language scene layout caption.
- **Step 3 — Prompt Fusion (`fuse_design_prompt`):** Combines predicted style + secondary influence (when confidence < 0.65) + detected room type, materials, lighting, scene caption, and user preferences into `image_generation_prompt` + `negative_prompt`.
- **Step 4 — Image Generation API:** Supports **Cloudflare Workers AI** (`@cf/black-forest-labs/flux-2-klein-9b`, with optional `input_image_0`) and **Hugging Face Inference API** (`black-forest-labs/FLUX.1-schnell` via `InferenceClient`), saving renders + `generation_manifest.json` into `models/eval_samples/`.

### 3.4 `notebooks/04_Evaluation_and_Benchmark.ipynb`
- **Classifier Evaluation (2,726 test images):** Top-1 Accuracy, Top-3 Accuracy, Macro-F1, Weighted-F1, Macro-Precision/Recall, 19×19 Normalized Confusion Matrix, Top-10 confused pairs, Per-class F1 bar chart, Expected Calibration Error (ECE) reliability diagram, and high-confidence error visualization.
- **Before vs. After Benchmark:** Compares legacy Keras EfficientNet-B0/B3 against the new fine-tuned HF model.
- **Closed-Loop Generation Evaluation:**
  - **SigLIP Image-Text Cosine Similarity & Alignment Score** between fused prompt and generated image.
  - **Closed-Loop Style Consistency:** Feeds generated renders back into the fine-tuned 19-class classifier to verify Top-1 and Top-3 style match rates.
- Exports `models/eval_reports/eval_report.json` and charts.

---

## 4. Current Backend (`backend/`)

- **Framework & Deployment:** Python + **Flask 3.1** + **Flask-CORS**, Vercel serverless entrypoints (`index.py` at root and `backend/index.py`, routed via `vercel.json`).
- **Key Files:**
  - `backend/app.py`: Serves static `frontend/` at `/` and exposes:
    - `GET /api/health` → `{"status": "ok"}`
    - `POST /api/generate-design` → executes a 3-stage pipeline:
      - **Stage 1 (`image_analysis_service.py`):** Decodes uploaded `spacePhoto` and `styleReference` (up to 10 MB) and calls **Gemini Vision (`gemini-2.5-flash`)** to extract `detected_style`, `style_palette`, `style_mood`, `style_materials`, `style_summary`, `detected_room_type`, `space_condition`, `space_notes`. `brandLogo` is preserved and forwarded directly to Cloudflare without Gemini text analysis.
      - **Stage 2 (`gemini_service.py`):** Normalizes bilingual/camelCase form payloads, strips raw base64 uploads, calls **Gemini Text (`gemini-2.5-flash`)** with structured JSON schema, and falls back deterministically (`build_fallback_design_concept`) if `GEMINI_API_KEY` is missing or Gemini fails.
      - **Stage 3 (`image_prompt_service.py` → `cloudflare_service.py`):** Routes **solely** to **Cloudflare Workers AI (`@cf/black-forest-labs/flux-2-klein-9b`)** via `multipart/form-data` (accepting `prompt`, `width`, `height`, and up to `input_image_0..3`). Returns `image_base64` + `image_mime_type` (`success` is `True` only when both concept and image succeed).
  - `backend/stability_service.py`: Kept for reference, disabled in automatic routing.
  - `_pollinations_generate` in `image_prompt_service.py`: Dev-only helper, disabled in production routing.
  - Unit tests: `backend/test_app_fallback.py`, `backend/test_cloudflare_service.py`, `backend/test_image_prompt_service.py`.

---

## 5. Current Frontend (`frontend/`)

- **Stack:** Vanilla **HTML5 + CSS3 + ES2020 JavaScript** (`frontend/index.html`, `frontend/style.css`, `frontend/script.js`), single-page application (SPA) with instant **EN ↔ AR (LTR/RTL)** language switching.
- **SPA Sections (10 `<section>` views in `index.html`):**
  1. `#home` — Hero, value proposition, preview card.
  2. `#how-it-works` — 4-step workflow overview.
  3. `#project-types` — Select from 4 project categories: `residential`, `commercial`, `administrative`, `hospitality`.
  4. `#upload-images` — Optional image uploads (`spacePhoto`, `styleReference`, `brandLogo`) converted to base64 data URIs with preview & removal.
  5. `#select-style` — Visual style cards (aligned with interior styles) + custom style input or skip option.
  6. `#form-residential`, `#form-commercial`, `#form-administrative`, `#form-hospitality` — Project-type-specific questionnaires (space/business type, area, dimensions, ceiling height, current condition, number of users/capacity, budget, color palette picker + colors to avoid, mood buttons, materials, lighting selector, multi-select furniture/equipment chips, zones/amenities, custom notes).
  7. `#results` — Displays generated image (base64 render or clear unavailable/error state), design brief, style direction, mood, HEX color palette swatches, materials, furniture, lighting, layout suggestions, and copyable `image_generation_prompt`.
- **API Integration (`script.js`):** Auto-sets `API_BASE = "http://127.0.0.1:5000"` on `localhost`/`127.0.0.1` (or `""` relative origin in production), submits JSON via `fetch(\`${API_BASE}/api/generate-design\`)`.

---

## 6. Known Gaps & Decisions Needed for Next Modifications

These are the exact areas where architectural advice / modifications are needed:

1. **Integrating the Fine-Tuned HF Model into the Backend:**
   - Currently `backend/image_analysis_service.py` relies solely on Gemini Vision for style detection and explicitly avoids local `torch`/`transformers` (due to Vercel serverless bundle limits).
   - Once `models/hf_style_classifier/` is trained on Colab, how should it be served in production — via **Hugging Face Inference Endpoints / Spaces**, a **dedicated Python GPU/CPU microservice (Render/Railway/HF Space)**, or **ONNX Runtime**?
2. **Style Taxonomy Alignment (19 Dataset Styles vs. Frontend Style Cards):**
   - Verify that every style option shown in `#select-style` (`frontend/index.html` / `script.js`) maps cleanly to the 19 Kaggle/HF classes (or maps gracefully when users pick styles outside the 19 classes).
3. **Frontend UX & Feature Enhancements:**
   - Exposing Top-3 style predictions & confidence from uploaded reference images directly in the UI before form submission (e.g., an instant "Auto-Detect Style from Image" preview on `#upload-images` / `#select-style`).
   - Adding a **Regenerate / Refine Prompt** action on `#results` and optional **Negative Prompt** visibility.
4. **Prompt & Image Generation Reliability:**
   - Currently `image_prompt_service.py` hard-fails if Cloudflare credentials are missing or quota (`10,000 Neurons/day`) is exhausted. Should Hugging Face Inference API (`FLUX.1-schnell`) or Gemini Imagen be added as an explicit configurable provider/fallback in `backend/`?
5. **Frontend Code Maintainability:**
   - `frontend/script.js` (~4,436 lines) duplicates palette, mood, avoid-color, and chip logic across `res*`, `com*`, `adm*`, and `hos*` prefixes. Refactoring into shared parameterized helpers would cut duplication substantially.
