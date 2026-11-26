# ROEYA — Trained Models Drop-In Folder

After finishing training on Google Colab and downloading `roeya_trained_models_bundle.zip` (generated at the end of Notebook 07):

- **Option A (Easiest):** Drop `roeya_trained_models_bundle.zip` directly inside `models/` (`models/roeya_trained_models_bundle.zip`). Notebooks 08 and 09 will extract it automatically.
- **Option B (Manual Unzip):** Extract the contents of the zip into the repository root so that this folder (`models/best_style_classifier/`) contains `roeya_model_meta.json`, `calibration_params.json`, and the Safetensors weights.
