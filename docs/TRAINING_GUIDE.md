# ROEYA — Google Colab Execution Guide (Drive-Optional)

## 1. Execution Principles

- **Zero Google Drive Requirement:** Every notebook runs in Colab's local `/content/` space by default (`USE_GOOGLE_DRIVE = False`). Mounting Google Drive is strictly optional.
- **Session Ephemerality Notice:** Files in `/content/` are deleted when a Colab runtime disconnects or expires. Always download the exported `.zip` bundle at the end of each training notebook (`AUTO_DOWNLOAD_BUNDLE_ZIP = True`).
- **No API Keys for Data/Training:** Notebooks `01` through `07` require **zero** API credentials.
- **Deterministic Data Recovery:** If a fresh Colab session starts without cached data, Notebooks `01`–`09` automatically download `stepanyarullin/interior-design-styles` via KaggleHub (with bounded retries) and apply the exact same `seed=42`, 16-band pHash LSH, `roeya-cleaned-v1` 70/15/15 split.

---

## 2. Step-by-Step Workflow Across Sessions

1. **Optional Data Audit (`01_Data_Exploration_and_Preprocessing.ipynb`):**
   - Set `GITHUB_REPO_URL` in Cell 1 if opening standalone in Colab, then run **Runtime → Run all**.
2. **Independent Model Training (`02`–`06`):**
   - Open any of `02_SigLIP2_Fine_Tuning.ipynb` .. `06_EfficientNetV2_Fine_Tuning.ipynb` in its own Colab Free `T4 GPU` session.
   - Cell 1 installs only missing dependencies (never overwrites Colab's CUDA PyTorch).
   - Each notebook runs the mandatory smoke test, Phase 1 (3 ep) + Phase 2 (6 ep), saves all 8 required artifacts, and automatically downloads **`roeya_<model_key>_artifacts_bundle.zip`** to your computer.
   - To resume an interrupted run later without Drive, set `INCLUDE_RESUME_CHECKPOINTS_IN_ZIP = True` when saving, and set `UPLOAD_CHECKPOINT_ZIP = True` in Cell 1 of the new session.
3. **Comparison, Calibration & Selection (`07_Model_Comparison_and_Selection.ipynb`):**
   - In a fresh Colab session, set `UPLOAD_MODEL_ZIPS = True` in Cell 1 (or place the 5 `roeya_<model_key>_artifacts_bundle.zip` files in `models/`), then run **Run all**.
   - Compares all models on validation metrics, model size, VRAM, and CPU/GPU latency; selects the winner by validation Macro-F1; fits validation Temperature Scaling; runs the frozen test evaluation; and downloads **`roeya_trained_models_bundle.zip`**.
4. **Multimodal Pipeline & End-to-End Evaluation (`08` & `09`):**
   - Set `UPLOAD_BUNDLE_ZIP = True` (or drop `roeya_trained_models_bundle.zip` into `models/`), add free API secrets (`OPENROUTER_API_KEY`, `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN`) if running live generation/ablation, and run **Run all**.
