"""Offline CPU unit and smoke tests for ROEYA five-model study and pipeline/ modules."""

from __future__ import annotations

import ast
import base64
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from PIL import Image
from pydantic import ValidationError

ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from pipeline.config import (
    CANONICAL_CLASSES,
    load_training_config,
    map_dataset_style_to_frontend,
    map_frontend_style_to_dataset,
)
from pipeline.data_utils import _group_near_duplicates, validate_cache_integrity
from pipeline.eval_utils import TemperatureScaler, compute_classification_metrics, evaluate_ood_rejection
from pipeline.image_gen import FreeCloudflareImageClient
from pipeline.llm_providers import DesignReasoningOutput, FreeMultimodalClient
from pipeline.modeling import (
    STUDY_MODEL_SPECS,
    UnifiedStyleClassifier,
    assert_no_double_rescaling,
    configure_trainable_layers,
    get_pinned_revision,
    get_study_spec,
    load_training_checkpoint,
    package_models_for_download,
    package_single_model_for_download,
    restore_colab_artifacts_from_drive,
    retry_call,
    save_training_checkpoint,
    unpack_models_bundle_if_present,
)


def _make_dummy_image_bytes(color=(120, 150, 180)) -> bytes:
    buf = io.BytesIO()
    Image.new("RGB", (64, 64), color=color).save(buf, format="JPEG")
    return buf.getvalue()


class TestNotebooksAndStudyConfig(unittest.TestCase):
    def test_all_nine_notebooks_exist_with_valid_json_and_ast(self):
        nbs = sorted((ROOT_DIR / "notebooks").glob("*.ipynb"))
        expected_prefixes = ("01_", "02_", "03_", "04_", "05_", "06_", "07_", "08_", "09_")
        self.assertEqual(len(nbs), 9)
        for nb_path, pref in zip(nbs, expected_prefixes):
            self.assertTrue(nb_path.name.startswith(pref), f"Unexpected notebook order/name: {nb_path.name}")
            nb = json.loads(nb_path.read_text(encoding="utf-8"))
            self.assertEqual(nb["nbformat"], 4)
            code_cells = [c for c in nb["cells"] if c["cell_type"] == "code"]
            self.assertGreater(len(code_cells), 0)
            for cell in code_cells:
                ast.parse("".join(cell["source"]))
            full_src = "\n".join("".join(c["source"]) for c in code_cells)
            self.assertIn("USE_GOOGLE_DRIVE = False", full_src, f"Drive must be optional & off by default in {nb_path.name}")
            self.assertNotIn("E:\\roya", full_src, f"Hardcoded local path found in {nb_path.name}")
            self.assertNotIn("E:/roya", full_src, f"Hardcoded local path found in {nb_path.name}")

    def test_five_study_models_pinned_and_apache_licensed(self):
        cfg = load_training_config(ROOT_DIR / "configs" / "training_config.yaml")
        expected_keys = ["siglip2", "dinov2", "convnextv2", "swin", "efficientnetv2"]
        self.assertEqual(list(STUDY_MODEL_SPECS.keys()), expected_keys)
        for mk in expected_keys:
            spec = get_study_spec(mk, cfg)
            self.assertEqual(spec["license"], "apache-2.0")
            self.assertIsNotNone(get_pinned_revision(mk, cfg))
            self.assertEqual(spec["batch_size"], 16)
            self.assertEqual(spec["gradient_accumulation_steps"], 2)
        self.assertTrue(cfg["training"]["phases"]["phase1_frozen_head"]["enabled"])
        self.assertTrue(cfg["training"]["phases"]["phase2_partial_finetune"]["enabled"])
        self.assertFalse(cfg["training"]["phases"]["phase3_full_finetune"]["enabled"])
        self.assertEqual(map_dataset_style_to_frontend("shabby-chic-style"), "Shabby Chic")
        self.assertEqual(map_frontend_style_to_dataset("Shabby Chic"), "shabby-chic-style")


class TestArchitecturePartialUnfreezeAndUnifiedWrapper(unittest.TestCase):
    def test_architecture_specific_partial_unfreezing_logic(self):
        class _DummySigLIP(nn.Module):
            def __init__(self):
                super().__init__()
                self.vision_model = nn.Module()
                self.vision_model.encoder = nn.Module()
                self.vision_model.encoder.layers = nn.ModuleList([nn.Linear(4, 4) for _ in range(6)])
                self.vision_model.post_layernorm = nn.LayerNorm(4)
                self.classifier = nn.Linear(4, 19)

        class _DummyDINO(nn.Module):
            def __init__(self):
                super().__init__()
                self.dinov2 = nn.Module()
                self.dinov2.encoder = nn.Module()
                self.dinov2.encoder.layer = nn.ModuleList([nn.Linear(4, 4) for _ in range(6)])
                self.dinov2.layernorm = nn.LayerNorm(4)
                self.classifier = nn.Linear(4, 19)

        class _DummyConvNeXt(nn.Module):
            def __init__(self):
                super().__init__()
                self.convnextv2 = nn.Module()
                self.convnextv2.encoder = nn.Module()
                self.convnextv2.encoder.stages = nn.ModuleList([nn.Linear(4, 4) for _ in range(4)])
                self.convnextv2.layernorm = nn.LayerNorm(4)
                self.classifier = nn.Linear(4, 19)

        class _DummySwin(nn.Module):
            def __init__(self):
                super().__init__()
                self.swin = nn.Module()
                self.swin.encoder = nn.Module()
                self.swin.encoder.layers = nn.ModuleList([nn.Linear(4, 4) for _ in range(4)])
                self.swin.layernorm = nn.LayerNorm(4)
                self.classifier = nn.Linear(4, 19)

        class _DummyEffNet(nn.Module):
            def __init__(self):
                super().__init__()
                self.blocks = nn.ModuleList([nn.Linear(4, 4) for _ in range(6)])
                self.conv_head = nn.Linear(4, 4)
                self.bn2 = nn.BatchNorm1d(4)
                self.classifier = nn.Linear(4, 19)

        cases = [
            ("siglip2", _DummySigLIP(), 2, "vision_model.encoder.layers.4", "vision_model.encoder.layers.0"),
            ("dinov2", _DummyDINO(), 2, "dinov2.encoder.layer.4", "dinov2.encoder.layer.0"),
            ("convnextv2", _DummyConvNeXt(), 2, "convnextv2.encoder.stages.2", "convnextv2.encoder.stages.0"),
            ("swin", _DummySwin(), 2, "swin.encoder.layers.2", "swin.encoder.layers.0"),
            ("efficientnetv2", _DummyEffNet(), 2, "blocks.4", "blocks.0"),
        ]
        for key, mod, n_unfreeze, active_prefix, frozen_prefix in cases:
            configure_trainable_layers(mod, model_key=key, mode="partial_finetune", unfreeze_last_n=n_unfreeze)
            params = dict(mod.named_parameters())
            self.assertTrue(params["classifier.weight"].requires_grad, key)
            self.assertTrue(params[f"{active_prefix}.weight"].requires_grad, key)
            self.assertFalse(params[f"{frozen_prefix}.weight"].requires_grad, key)

    def test_unified_classifier_predict_interface_architecture_agnostic(self):
        tiny = nn.Sequential(nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(3, 19))
        meta = {
            "model_key": "convnextv2",
            "model_id": "facebook/convnextv2-tiny-22k-224",
            "revision": "9cba4896",
            "backend": "transformers",
            "image_size": 224,
            "mean": [0.485, 0.456, 0.406],
            "std": [0.229, 0.224, 0.225],
            "id2label": {str(i): c for i, c in enumerate(CANONICAL_CLASSES)},
        }
        clf = UnifiedStyleClassifier(tiny, meta=meta, calibration={"temperature": 1.25, "uncertainty_threshold": 0.45, "ood_entropy_threshold": 2.2})
        res = clf.predict(Image.new("RGB", (64, 64), color=(100, 120, 140)), top_k=3)
        self.assertEqual(res["model_key"], "convnextv2")
        self.assertTrue(res["calibrated"])
        self.assertEqual(len(res["top3_predictions"]), 3)
        self.assertIn(res["top1_style"], CANONICAL_CLASSES)


class TestCacheCheckpointCalibrationAndSafety(unittest.TestCase):
    def test_cache_integrity_and_multiband_lsh(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean = Path(tmp) / "cleaned_data"
            rows = []
            for split in ("train", "val", "test"):
                for idx, cls_name in enumerate(CANONICAL_CLASSES):
                    d = clean / split / cls_name
                    d.mkdir(parents=True, exist_ok=True)
                    (d / f"{split}_{idx}.jpg").write_bytes(_make_dummy_image_bytes((idx * 9, len(split) * 30, 80)))
                    rows.append({"split": split, "class": cls_name, "file_md5": f"{split}_{idx}", "pixel_hash": f"px_{split}_{idx}", "group_id": f"g_{split}_{idx}"})
            (clean / "class_names.json").write_text(json.dumps(CANONICAL_CLASSES), encoding="utf-8")
            self.assertFalse(validate_cache_integrity(clean, "roeya-cleaned-v1", 42, 16, 10, "2.0")["valid"])

            pd.DataFrame(rows).to_csv(clean / "manifest.csv", index=False)
            (clean / "dataset_version.json").write_text(json.dumps({
                "pipeline_schema_version": "2.0", "dataset_version": "roeya-cleaned-v1", "seed": 42, "phash_size": 16, "phash_threshold": 10
            }), encoding="utf-8")
            self.assertTrue(validate_cache_integrity(clean, "roeya-cleaned-v1", 42, 16, 10, "2.0")["valid"])

        class _BitHash:
            def __init__(self, hex_str: str):
                self.hex_str = hex_str
            def __str__(self) -> str:
                return self.hex_str
            def __sub__(self, other: "_BitHash") -> int:
                return bin(int(self.hex_str, 16) ^ int(other.hex_str, 16)).count("1")

        groups = _group_near_duplicates([{"phash": _BitHash("0" * 64)}, {"phash": _BitHash("3" + "0" * 63)}], threshold=10)
        self.assertEqual(groups[0], groups[1])

    def test_checkpoint_compat_double_rescale_and_drive_restore(self):
        with self.assertRaises(AssertionError):
            assert_no_double_rescaling((torch.rand(2, 3, 224, 224) / 255.0 - 0.5) / 0.5)

        with tempfile.TemporaryDirectory() as tmp:
            ckpt = Path(tmp) / "latest.pt"
            m1 = nn.Linear(8, 19)
            o1 = torch.optim.AdamW(m1.parameters(), lr=1e-3)
            s1 = torch.optim.lr_scheduler.CosineAnnealingLR(o1, T_max=10)
            m1(torch.randn(2, 8)).sum().backward(); o1.step(); o1.zero_grad(); s1.step()
            compat = {"dataset_version": "roeya-cleaned-v1", "model_key": "swin", "model_id": "microsoft/swin-tiny-patch4-window7-224", "model_revision": "d00d478bfaf1f417d34a1186673ad4b4be264c51", "mode": "partial_finetune", "label2id": {"a": 0}, "unfreeze_last_n": 2, "batch_size": 16, "gradient_accumulation_steps": 2, "total_steps": 10}
            save_training_checkpoint(ckpt, m1, o1, s1, None, epoch=1, best_metric=0.6, history=[{"epoch": 1}], compat_meta=compat)

            m2 = nn.Linear(8, 19)
            with self.assertRaises(ValueError):
                load_training_checkpoint(ckpt, m2, expected_compat={**compat, "model_key": "dinov2"})

            o2 = torch.optim.AdamW(m2.parameters(), lr=1e-3)
            s2 = torch.optim.lr_scheduler.CosineAnnealingLR(o2, T_max=20)
            res = load_training_checkpoint(ckpt, m2, o2, s2, expected_compat={**compat, "batch_size": 8, "total_steps": 20})
            self.assertTrue(res["scheduler_realigned"])

            proj, drv = Path(tmp) / "proj", Path(tmp) / "drv"
            (drv / "models" / "experiments" / "swin").mkdir(parents=True)
            (drv / "models" / "experiments" / "swin" / "experiment_summary.json").write_text("{}", encoding="utf-8")
            restored = restore_colab_artifacts_from_drive(proj, drv)
            self.assertTrue(restored["experiments"])

            # Verify download bundle excludes .pt checkpoints and unpacks cleanly locally
            (proj / "models" / "best_style_classifier").mkdir(parents=True)
            (proj / "models" / "best_style_classifier" / "roeya_model_meta.json").write_text('{"model_key":"swin"}', encoding="utf-8")
            (proj / "models" / "experiments" / "swin" / "latest_checkpoint.pt").write_bytes(b"heavy")
            zip_out = Path(tmp) / "roeya_trained_models_bundle.zip"
            package_models_for_download(proj, zip_out)

            target_proj = Path(tmp) / "local_repo"
            (target_proj / "models").mkdir(parents=True)
            (target_proj / "models" / "roeya_trained_models_bundle.zip").write_bytes(zip_out.read_bytes())
            self.assertTrue(unpack_models_bundle_if_present(target_proj))
            self.assertTrue((target_proj / "models" / "best_style_classifier" / "roeya_model_meta.json").exists())
            self.assertFalse((target_proj / "models" / "experiments" / "swin" / "latest_checkpoint.pt").exists())

            # Verify per-model download packaging & retry_call bounded retries
            single_zip = Path(tmp) / "roeya_swin_artifacts_bundle.zip"
            package_single_model_for_download(proj, "swin", single_zip, include_resume_checkpoints=False)
            self.assertTrue(single_zip.exists())

            attempts = {"n": 0}
            def _flaky():
                attempts["n"] += 1
                if attempts["n"] < 2:
                    raise ConnectionError("transient")
                return "ok"
            self.assertEqual(retry_call(_flaky, max_retries=2, base_delay=0.01, label="flaky"), "ok")

    def test_free_api_allowlist_pricing_and_cloudflare_budgets(self):
        fake_catalog = MagicMock(status_code=200)
        fake_catalog.json.return_value = {"data": [{"id": "nvidia/nemotron-3.5-super-vl:free", "pricing": {"prompt": "0.001", "completion": "0.002"}}]}
        llm = FreeMultimodalClient(provider="openrouter", openrouter_model="nvidia/nemotron-3.5-super-vl:free", verify_live_pricing=True)
        with patch("pipeline.llm_providers.requests.get", return_value=fake_catalog):
            with self.assertRaises(ValueError):
                llm.verify_openrouter_free_pricing("nvidia/nemotron-3.5-super-vl:free")

        with self.assertRaises(ValidationError):
            DesignReasoningOutput(design_brief="b", concept_summary="c", style_direction="s", mood="m", image_generation_prompt="")

        cf = FreeCloudflareImageClient(model_id="@cf/black-forest-labs/flux-2-klein-4b", max_requests_per_session=1, max_neurons_per_session=200)
        ok_resp = MagicMock(status_code=200)
        ok_resp.json.return_value = {"result": {"image": base64.b64encode(_make_dummy_image_bytes()).decode("utf-8")}, "success": True}
        with patch.dict("os.environ", {"CLOUDFLARE_ACCOUNT_ID": "acc", "CLOUDFLARE_API_TOKEN": "tok"}), patch("pipeline.image_gen.requests.post", return_value=ok_resp):
            self.assertEqual(cf.generate("p1")["status"], "success")
            self.assertEqual(cf.generate("p2")["status"], "budget_limit_reached")


if __name__ == "__main__":
    unittest.main()
