<div align="center">
  <img src="frontend/assets/images/hero-design.jpeg" alt="ROEYA Logo" width="130" />
  <h1>ROEYA | رؤيــة</h1>
  <p><strong>AI-Powered Interior Design Assistant for Creative Professionals</strong></p>

  [![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
  [![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
  [![PyTorch](https://img.shields.io/badge/PyTorch-Deep_Learning-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)](https://pytorch.org)
  [![HuggingFace](https://img.shields.io/badge/Transformers-timm-FFD21E?style=flat-square&logo=huggingface&logoColor=black)](https://huggingface.co)
  [![Status](https://img.shields.io/badge/Status-In_Development-1E3A5F?style=flat-square)]()
</div>

---

## Overview

**ROEYA** is a bilingual (English / Arabic) AI interior design assistant built to bridge client discovery and initial visual concepting.

### Problem & Target Users
Interior designers, architects, decor engineers, design students, and freelance creatives routinely spend hours collecting scattered client preferences, interpreting ambiguous style descriptions, and assembling initial moodboards from scratch. ROEYA streamlines this early design phase by converting structured spatial requirements and reference images into an organized design brief and an initial photorealistic render—supporting the designer's workflow rather than replacing creative judgment.

---

## Key Features

- **Four Project Categories:** Tailored requirement workflows for Residential, Commercial, Administrative, and Hospitality spaces.
- **Bilingual SPA (EN / AR):** Instant English (LTR) and Arabic (RTL) switching without page reloads.
- **Multimodal Image Uploads:** Accepts optional space photos, style reference images, and brand logos (up to 10 MB).
- **Structured Design Concept:** Generates a design brief, style direction, mood, HEX color palette, materials, furniture, lighting, and layout recommendations, with deterministic fallback when text APIs are unavailable.
- **Interactive Color & Material Selection:** Curated palette presets with live visual previews, avoid-color constraints, and multi-select furniture/equipment chips.
- **Photorealistic Rendering:** Produces a tailored architectural visualization prompt and renders a design preview through a single API workflow.

---

## AI Pipeline & Technologies

### Live Application Pipeline
1. **Visual Analysis:** Uploaded space photos and style references are analyzed to extract room type, current condition, spatial notes, style signals, materials, and mood (`Gemini 2.5 Flash` Vision).
2. **Design Reasoning:** Normalized user inputs and visual signals are synthesized into a structured JSON design concept and engineered image prompt (`Gemini 2.5 Flash` + deterministic fallback).
3. **Image Generation:** Prompt constraints and optional reference images are routed to `Cloudflare Workers AI` (`FLUX.2`) to return a base64-encoded interior render.

| Layer | Technologies |
|---|---|
| Frontend | Vanilla HTML5, CSS3, JavaScript (ES2020) |
| Backend | Python 3.10+, Flask 3.1, Flask-CORS, Vercel-ready WSGI |
| Vision & Reasoning | Google Gemini 2.5 Flash, OpenRouter Free VLMs (research pipeline) |
| Image Generation | Cloudflare Workers AI (`FLUX.2 [klein]`) |
| ML Experimentation | PyTorch, Hugging Face `transformers`, `timm`, `scikit-learn`, `pydantic` |

---

## Five-Model Comparative Study (In Development)

Alongside the web application, ROEYA includes a 9-notebook Computer Vision and Multimodal experimentation pipeline targeting **19 interior design styles** on a leak-free, deduplicated dataset of **18,161 images** (`12,715` train / `2,720` val / `2,726` test; derived from Kaggle `stepanyarullin/interior-design-styles`).

Five open-weight (`Apache-2.0`) pretrained architectures are configured under a controlled 3-phase fine-tuning protocol (`Phase 1` frozen head, `Phase 2` partial backbone unfreezing, `Phase 3` optional finalist full fine-tuning):

| Model | Checkpoint | Backend |
|---|---|---|
| Google SigLIP 2 Base | `google/siglip2-base-patch16-224` | `transformers` |
| Meta DINOv2 Base | `facebook/dinov2-base` | `transformers` |
| ConvNeXt V2 Tiny | `facebook/convnextv2-tiny-22k-224` | `transformers` |
| Swin Transformer Tiny | `microsoft/swin-tiny-patch4-window7-224` | `transformers` |
| EfficientNetV2-S | `timm/tf_efficientnetv2_s.in21k_ft_in1k` | `timm` |

Validation selection, temperature-scaling calibration, inference latency benchmarking, frozen test evaluation, and architecture-agnostic multimodal integration are implemented in `notebooks/` and `pipeline/` and await full GPU training execution on Google Colab.

---

## Interface Previews

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/1.png" alt="ROEYA Landing Hero" width="100%" />
      <br />
      <sub><b>Landing Hero (Arabic RTL)</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/2.png" alt="How ROEYA Works" width="100%" />
      <br />
      <sub><b>4-Step Workflow Overview</b></sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/3.png" alt="Project Type Selection" width="100%" />
      <br />
      <sub><b>Step 1: Project Type Selection</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/4.png" alt="Multimodal Image Upload" width="100%" />
      <br />
      <sub><b>Step 2: Space, Style &amp; Logo Upload</b></sub>
    </td>
  </tr>
</table>

<p align="center">
  <img src="assets/readme/5.png" alt="19 Interior Design Styles Grid" width="90%" />
  <br />
  <sub><b>Step 3: 19 Interior Design Style Categories (English LTR)</b></sub>
</p>

<table>
  <tr>
    <td align="center" width="50%">
      <img src="assets/readme/6.png" alt="Soft Pastel Palette Preview" width="100%" />
      <br />
      <sub><b>Step 4: Interactive Palette Preview — Soft Pastel</b></sub>
    </td>
    <td align="center" width="50%">
      <img src="assets/readme/7.png" alt="Olive and Cream Palette Preview" width="100%" />
      <br />
      <sub><b>Step 4: Interactive Palette Preview — Olive &amp; Cream</b></sub>
    </td>
  </tr>
</table>

---

## Project Structure

```text
roeya_ai_interior_design/
├── assets/readme/            # UI preview screenshots
├── backend/                  # Flask API, Gemini & Cloudflare services, and unit tests
├── configs/                  # Shared YAML training and provider configuration
├── docs/                     # Dataset card, model card, training guide & overview
├── frontend/                 # Bilingual SPA (HTML, CSS, JavaScript, image assets)
├── notebooks/                # 01 Data -> 02-06 Five Models -> 07 Selection -> 08-09 Eval
├── pipeline/                 # Reusable data, modeling, calibration, and provider modules
├── tests/                    # Offline CPU unit and smoke tests for pipeline/
└── requirements-colab.txt    # Pinned Colab dependencies
```

---

## Quick Start

### Run the Web Application Locally

```bash
git clone https://github.com/samahelmenady/roeya_ai_interior_design.git
cd roeya_ai_interior_design
pip install -r backend/requirements.txt
cp backend/.env.example backend/.env   # Add GEMINI_API_KEY and Cloudflare credentials
python backend/app.py                  # Serves UI and API at http://127.0.0.1:5000
```

### Run Offline Verification Tests

```bash
python -m unittest discover -s tests -v
```

For Google Colab GPU training and evaluation instructions, see [`docs/TRAINING_GUIDE.md`](docs/TRAINING_GUIDE.md).

---

## Current Development Status

ROEYA is actively under development:
- **Completed:** Bilingual web interface, Flask API with deterministic fallback, Cloudflare image generation integration, leak-free 19-class dataset pipeline, five-model training and evaluation notebooks, and offline unit tests.
- **In Progress:** Executing full GPU fine-tuning across all five candidate architectures on Google Colab, benchmarking validation Macro-F1 vs. latency/model size, and validating the final frozen test and calibration metrics.
- **Planned:** Integrating the winning calibrated classifier into the production backend and updating this README with final experimental benchmarks.
