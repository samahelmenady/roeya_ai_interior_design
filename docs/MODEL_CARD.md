# MODEL CARD — ROEYA Five-Model Comparative Style Classifier Study

## Candidate Architectures (All Free, Open-Weight, Apache-2.0)

| Key | Model | Checkpoint ID | Backend | Pinned SHA | License | Native / Study Input |
|---|---|---|---|---|---|---|
| `siglip2` | Google SigLIP 2 Base | `google/siglip2-base-patch16-224` | `transformers` | `75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2` | `apache-2.0` | 224×224 (`[0.5, 0.5, 0.5]`) |
| `dinov2` | Meta DINOv2 Base | `facebook/dinov2-base` | `transformers` | `f9e44c814b77203eaa57a6bdbbd535f21ede1415` | `apache-2.0` | 224×224 (ImageNet norm) |
| `convnextv2` | ConvNeXt V2 Tiny | `facebook/convnextv2-tiny-22k-224` | `transformers` | `9cba4896e97bb86b1eb609e482a2149d84f345bc` | `apache-2.0` | 224×224 (ImageNet norm) |
| `swin` | Swin Transformer Tiny | `microsoft/swin-tiny-patch4-window7-224` | `transformers` | `d00d478bfaf1f417d34a1186673ad4b4be264c51` | `apache-2.0` | 224×224 (ImageNet norm) |
| `efficientnetv2` | EfficientNetV2-S | `timm/tf_efficientnetv2_s.in21k_ft_in1k` | `timm` | `ea9abc143ea2b9d8e1ec1de277bce02149b9cf0e` | `apache-2.0` | 224×224 (from flexible 300×300, `[0.5, 0.5, 0.5]`) |

## Selection & Export Policy

- **Unified Winner Directory:** `models/best_style_classifier/` (Safetensors weights, `roeya_model_meta.json`, `training_metadata.json`, processor files where applicable, and validation-fitted `calibration_params.json`).
- **Selection Rule:** Best model selected strictly by **validation Macro-F1** (with deployment efficiency: model size & CPU/GPU latency considered). Test metrics are never used for selection, tuning, or threshold fitting.

## Experimental Results

> *Metrics below will be populated only after executing Notebooks 02–07 on Google Colab GPU.*

| Model | Best Phase | Val Acc | Val Top-3 | Val Macro-F1 | Size (MB) | CPU Latency (ms) | Frozen Test Macro-F1 |
|---|---|---|---|---|---|---|---|
| `siglip2` | Pending | Pending | Pending | Pending | Pending | Pending | Pending (if selected) |
| `dinov2` | Pending | Pending | Pending | Pending | Pending | Pending | Pending (if selected) |
| `convnextv2` | Pending | Pending | Pending | Pending | Pending | Pending | Pending (if selected) |
| `swin` | Pending | Pending | Pending | Pending | Pending | Pending | Pending (if selected) |
| `efficientnetv2` | Pending | Pending | Pending | Pending | Pending | Pending | Pending (if selected) |

## Intended Use & Future Serving

- Loaded architecture-agnostically by `pipeline.modeling.UnifiedStyleClassifier.from_dir(...)` in Notebooks 07–09.
- Production `backend/` remains untouched until Colab experimental benchmarks confirm the winning model.
