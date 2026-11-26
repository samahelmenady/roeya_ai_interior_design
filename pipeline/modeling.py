"""Five-architecture model loading, retries, Safetensors export, checkpoint resume, zip I/O, and unified inference."""

from __future__ import annotations

import json
import logging
import shutil
import time
import zipfile
from pathlib import Path
from typing import Any, Callable, TypeVar

import numpy as np
import torch
import torch.nn as nn
from PIL import Image, ImageOps
from torch.utils.data import Dataset
from torchvision import transforms

from .config import CANONICAL_CLASSES, map_dataset_style_to_frontend, map_frontend_style_to_dataset
from .data_utils import IMAGE_EXTS
from .eval_utils import softmax_np

logger = logging.getLogger(__name__)
_T = TypeVar("_T")

STUDY_MODEL_SPECS: dict[str, dict[str, Any]] = {
    "siglip2": {
        "display_name": "Google SigLIP 2 Base",
        "model_id": "google/siglip2-base-patch16-224",
        "backend": "transformers",
        "expected_model_type": "siglip",
        "revision": "75de2d55ec2d0b4efc50b3e9ad70dba96a7b2fa2",
        "license": "apache-2.0",
        "supports_zero_shot": True,
        "image_size": 224,
        "mean": [0.5, 0.5, 0.5],
        "std": [0.5, 0.5, 0.5],
    },
    "dinov2": {
        "display_name": "Meta DINOv2 Base",
        "model_id": "facebook/dinov2-base",
        "backend": "transformers",
        "expected_model_type": "dinov2",
        "revision": "f9e44c814b77203eaa57a6bdbbd535f21ede1415",
        "license": "apache-2.0",
        "supports_zero_shot": False,
        "image_size": 224,
        "mean": [0.485, 0.456, 0.406],
        "std": [0.229, 0.224, 0.225],
    },
    "convnextv2": {
        "display_name": "ConvNeXt V2 Tiny",
        "model_id": "facebook/convnextv2-tiny-22k-224",
        "backend": "transformers",
        "expected_model_type": "convnextv2",
        "revision": "9cba4896e97bb86b1eb609e482a2149d84f345bc",
        "license": "apache-2.0",
        "supports_zero_shot": False,
        "image_size": 224,
        "mean": [0.485, 0.456, 0.406],
        "std": [0.229, 0.224, 0.225],
    },
    "swin": {
        "display_name": "Swin Transformer Tiny",
        "model_id": "microsoft/swin-tiny-patch4-window7-224",
        "backend": "transformers",
        "expected_model_type": "swin",
        "revision": "d00d478bfaf1f417d34a1186673ad4b4be264c51",
        "license": "apache-2.0",
        "supports_zero_shot": False,
        "image_size": 224,
        "mean": [0.485, 0.456, 0.406],
        "std": [0.229, 0.224, 0.225],
    },
    "efficientnetv2": {
        "display_name": "EfficientNetV2-S",
        "model_id": "timm/tf_efficientnetv2_s.in21k_ft_in1k",
        "backend": "timm",
        "expected_model_type": "efficientnetv2",
        "revision": "ea9abc143ea2b9d8e1ec1de277bce02149b9cf0e",
        "license": "apache-2.0",
        "supports_zero_shot": False,
        "image_size": 224,
        "mean": [0.5, 0.5, 0.5],
        "std": [0.5, 0.5, 0.5],
    },
}


def retry_call(fn: Callable[[], _T], max_retries: int = 3, base_delay: float = 3.0, label: str = "operation") -> _T:
    """Execute a network/download operation with bounded exponential backoff."""
    last_exc: Exception | None = None
    for attempt in range(max_retries + 1):
        try:
            return fn()
        except Exception as exc:
            last_exc = exc
            if attempt >= max_retries:
                break
            wait = base_delay * (2 ** attempt)
            logger.warning("%s failed (attempt %d/%d): %s — retrying in %.1fs", label, attempt + 1, max_retries + 1, exc, wait)
            time.sleep(wait)
    raise RuntimeError(f"{label} failed after {max_retries + 1} attempts: {last_exc}") from last_exc


def get_study_spec(model_key: str, cfg: dict[str, Any] | None = None) -> dict[str, Any]:
    if model_key not in STUDY_MODEL_SPECS:
        raise KeyError(f"Unknown study model_key '{model_key}'. Valid: {list(STUDY_MODEL_SPECS)}")
    spec = dict(STUDY_MODEL_SPECS[model_key])
    if cfg and model_key in cfg.get("study_models", {}):
        spec.update(cfg["study_models"][model_key])
    return spec


def get_pinned_revision(model_key_or_id: str, cfg: dict[str, Any] | None = None) -> str | None:
    if model_key_or_id in STUDY_MODEL_SPECS:
        return get_study_spec(model_key_or_id, cfg).get("revision")
    for k, v in STUDY_MODEL_SPECS.items():
        if v["model_id"] == model_key_or_id:
            return get_study_spec(k, cfg).get("revision")
    return None


def forward_logits(model: nn.Module, pixel_values: torch.Tensor) -> torch.Tensor:
    out = model(pixel_values)
    return out.logits if hasattr(out, "logits") else out


def build_transforms(
    img_size: int = 224,
    mean: list[float] | None = None,
    std: list[float] | None = None,
    is_train: bool = True,
) -> transforms.Compose:
    mean = mean or [0.5, 0.5, 0.5]
    std = std or [0.5, 0.5, 0.5]
    if is_train:
        return transforms.Compose([
            transforms.RandomResizedCrop(img_size, scale=(0.80, 1.0)),
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.ColorJitter(brightness=0.12, contrast=0.12, saturation=0.12, hue=0.02),
            transforms.ToTensor(),
            transforms.Normalize(mean=mean, std=std),
        ])
    return transforms.Compose([
        transforms.Resize(int(round(img_size * 1.14))),
        transforms.CenterCrop(img_size),
        transforms.ToTensor(),
        transforms.Normalize(mean=mean, std=std),
    ])


def assert_no_double_rescaling(batch_tensor: torch.Tensor) -> None:
    t_min = float(batch_tensor.min().item())
    t_max = float(batch_tensor.max().item())
    t_std = float(batch_tensor.std().item())
    if t_max > 10.0 or t_min < -10.0:
        raise AssertionError(f"Tensor out of normalized range [{t_min:.2f}, {t_max:.2f}]; missing normalization?")
    if t_std < 0.03:
        raise AssertionError(f"Tensor std={t_std:.5f} collapsed; likely double-rescaled by 1/255.")


class InteriorStyleDataset(Dataset):
    """Deterministic dataset reading `split/<class_name>/*` with EXIF-normalized RGB."""

    def __init__(self, split_dir: Path, label2id: dict[str, int], transform: Any = None):
        self.samples: list[tuple[str, int]] = []
        self.transform = transform
        for cls_name, idx in sorted(label2id.items()):
            cls_dir = split_dir / cls_name
            if not cls_dir.is_dir():
                continue
            for p in sorted(cls_dir.iterdir()):
                if p.is_file() and p.suffix.lower() in IMAGE_EXTS:
                    self.samples.append((str(p), idx))

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, idx: int) -> tuple[torch.Tensor, int]:
        path, label = self.samples[idx]
        with Image.open(path) as im:
            rgb = ImageOps.exif_transpose(im).convert("RGB")
        if self.transform is not None:
            rgb = self.transform(rgb)
        return rgb, label


def verify_model_spec_compatibility(model_key: str, cfg: dict[str, Any] | None = None) -> dict[str, Any]:
    spec = get_study_spec(model_key, cfg)
    model_id = spec["model_id"]
    rev = spec.get("revision")

    if spec["backend"] == "transformers":
        from transformers import AutoConfig, AutoImageProcessor

        hf_cfg = retry_call(lambda: AutoConfig.from_pretrained(model_id, revision=rev), label=f"AutoConfig({model_id})")
        if getattr(hf_cfg, "model_type", None) != spec["expected_model_type"]:
            raise ValueError(f"Expected model_type={spec['expected_model_type']}, got {getattr(hf_cfg, 'model_type', None)}")
        proc = retry_call(lambda: AutoImageProcessor.from_pretrained(model_id, revision=rev), label=f"AutoImageProcessor({model_id})")
        img_proc = getattr(proc, "image_processor", proc)
        mean = list(getattr(img_proc, "image_mean", spec["mean"]))
        std = list(getattr(img_proc, "image_std", spec["std"]))
        return {**spec, "mean": mean, "std": std, "verified_model_type": hf_cfg.model_type}

    if spec["backend"] == "timm":
        import timm
        from huggingface_hub import hf_hub_download

        cfg_file = retry_call(lambda: hf_hub_download(repo_id=model_id, filename="config.json", revision=rev), label=f"hf_hub_download({model_id})")
        raw_cfg = json.loads(Path(cfg_file).read_text(encoding="utf-8"))
        pcfg = raw_cfg.get("pretrained_cfg", {})
        return {
            **spec,
            "mean": list(pcfg.get("mean", spec["mean"])),
            "std": list(pcfg.get("std", spec["std"])),
            "native_input_size": pcfg.get("input_size"),
            "timm_version": timm.__version__,
        }

    raise ValueError(f"Unsupported backend: {spec['backend']}")


def configure_trainable_layers(
    model: nn.Module,
    model_key: str,
    mode: str,
    unfreeze_last_n: int = 2,
) -> nn.Module:
    if mode == "full_finetune":
        for p in model.parameters():
            p.requires_grad = True
        return model

    if mode == "frozen_head":
        for name, p in model.named_parameters():
            p.requires_grad = "classifier" in name
        return model

    if mode == "partial_finetune":
        for p in model.parameters():
            p.requires_grad = False

        for name, p in model.named_parameters():
            if any(k in name for k in ("classifier", "post_layernorm", "layernorm", "vision_model.head", "conv_head", "bn2")):
                if "encoder" not in name and "blocks" not in name:
                    p.requires_grad = True

        if model_key == "siglip2" and hasattr(model, "vision_model"):
            for layer in model.vision_model.encoder.layers[-unfreeze_last_n:]:
                for p in layer.parameters():
                    p.requires_grad = True
        elif model_key == "dinov2" and hasattr(model, "dinov2"):
            for layer in model.dinov2.encoder.layer[-unfreeze_last_n:]:
                for p in layer.parameters():
                    p.requires_grad = True
        elif model_key == "convnextv2" and hasattr(model, "convnextv2"):
            for stage in model.convnextv2.encoder.stages[-unfreeze_last_n:]:
                for p in stage.parameters():
                    p.requires_grad = True
        elif model_key == "swin" and hasattr(model, "swin"):
            for layer in model.swin.encoder.layers[-unfreeze_last_n:]:
                for p in layer.parameters():
                    p.requires_grad = True
        elif model_key == "efficientnetv2" and hasattr(model, "blocks"):
            for block in model.blocks[-unfreeze_last_n:]:
                for p in block.parameters():
                    p.requires_grad = True
        else:
            raise ValueError(f"Partial unfreeze structure not found on {model_key}")
        return model

    raise ValueError(f"Unsupported training mode: {mode}")


def load_study_model(
    model_key: str,
    label2id: dict[str, int],
    id2label: dict[int, str],
    mode: str = "partial_finetune",
    cfg: dict[str, Any] | None = None,
) -> tuple[nn.Module, dict[str, Any]]:
    spec = verify_model_spec_compatibility(model_key, cfg)
    model_id = spec["model_id"]
    rev = spec.get("revision")

    if spec["backend"] == "transformers":
        from transformers import AutoImageProcessor, AutoModelForImageClassification

        processor = retry_call(lambda: AutoImageProcessor.from_pretrained(model_id, revision=rev), label=f"Processor({model_id})")
        model = retry_call(
            lambda: AutoModelForImageClassification.from_pretrained(
                model_id,
                revision=rev,
                num_labels=len(label2id),
                label2id=label2id,
                id2label={int(k): v for k, v in id2label.items()},
                ignore_mismatched_sizes=True,
            ),
            label=f"Weights({model_id})",
        )
    elif spec["backend"] == "timm":
        import timm

        processor = None
        model = retry_call(
            lambda: timm.create_model(f"hf-hub:{model_id}", pretrained=True, num_classes=len(label2id), drop_rate=0.2),
            label=f"timm({model_id})",
        )
    else:
        raise ValueError(f"Unsupported backend: {spec['backend']}")

    model = configure_trainable_layers(model, model_key=model_key, mode=mode, unfreeze_last_n=int(spec.get("unfreeze_last_n", 2)))
    preprocess_info = {
        "model_key": model_key,
        "display_name": spec["display_name"],
        "model_id": model_id,
        "backend": spec["backend"],
        "revision": rev,
        "license": spec["license"],
        "image_size": int(spec["image_size"]),
        "mean": list(spec["mean"]),
        "std": list(spec["std"]),
        "processor": processor,
    }
    return model, preprocess_info


def get_param_groups(model: nn.Module, backbone_lr: float, head_lr: float) -> list[dict[str, Any]]:
    backbone_params = [p for n, p in model.named_parameters() if p.requires_grad and "classifier" not in n]
    head_params = [p for n, p in model.named_parameters() if p.requires_grad and "classifier" in n]
    groups = []
    if backbone_params:
        groups.append({"params": backbone_params, "lr": backbone_lr})
    if head_params:
        groups.append({"params": head_params, "lr": head_lr})
    return groups


def save_training_checkpoint(
    checkpoint_path: Path,
    model: nn.Module,
    optimizer: torch.optim.Optimizer,
    scheduler: Any,
    scaler: Any,
    epoch: int,
    best_metric: float,
    history: list[dict[str, Any]],
    compat_meta: dict[str, Any],
) -> Path:
    checkpoint_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = checkpoint_path.with_suffix(".tmp")
    payload = {
        "epoch": epoch,
        "best_metric": float(best_metric),
        "model_state_dict": model.state_dict(),
        "optimizer_state_dict": optimizer.state_dict(),
        "scheduler_state_dict": scheduler.state_dict() if scheduler is not None else None,
        "scaler_state_dict": scaler.state_dict() if scaler is not None else None,
        "history": history,
        "compat_meta": compat_meta,
    }
    torch.save(payload, tmp_path)
    tmp_path.replace(checkpoint_path)
    return checkpoint_path


def verify_checkpoint_compatibility(saved_meta: dict[str, Any], expected_meta: dict[str, Any]) -> None:
    strict_keys = ("dataset_version", "model_key", "model_id", "model_revision", "mode", "label2id", "unfreeze_last_n")
    for k in strict_keys:
        if k in expected_meta and saved_meta.get(k) != expected_meta.get(k):
            raise ValueError(
                f"Checkpoint incompatibility on '{k}': saved={saved_meta.get(k)!r} vs current={expected_meta.get(k)!r}."
            )


def load_training_checkpoint(
    checkpoint_path: Path,
    model: nn.Module,
    optimizer: torch.optim.Optimizer | None = None,
    scheduler: Any = None,
    scaler: Any = None,
    expected_compat: dict[str, Any] | None = None,
    map_location: str | torch.device = "cpu",
) -> dict[str, Any]:
    if not checkpoint_path.exists():
        raise FileNotFoundError(f"Checkpoint not found: {checkpoint_path}")

    state = torch.load(checkpoint_path, map_location=map_location, weights_only=False)
    saved_meta = state.get("compat_meta", {})
    if expected_compat is not None:
        verify_checkpoint_compatibility(saved_meta, expected_compat)

    model.load_state_dict(state["model_state_dict"])
    if optimizer is not None and state.get("optimizer_state_dict") is not None:
        optimizer.load_state_dict(state["optimizer_state_dict"])
    if scaler is not None and state.get("scaler_state_dict") is not None:
        scaler.load_state_dict(state["scaler_state_dict"])

    batch_changed = bool(
        expected_compat
        and (
            saved_meta.get("batch_size") != expected_compat.get("batch_size")
            or saved_meta.get("gradient_accumulation_steps") != expected_compat.get("gradient_accumulation_steps")
        )
    )
    scheduler_realigned = False
    if scheduler is not None and state.get("scheduler_state_dict") is not None:
        if not batch_changed:
            scheduler.load_state_dict(state["scheduler_state_dict"])
        else:
            saved_total = max(1, int(saved_meta.get("total_steps", 1)))
            saved_last = int(state["scheduler_state_dict"].get("last_epoch", 0))
            frac = min(1.0, max(0.0, saved_last / saved_total))
            new_total = max(1, int(expected_compat.get("total_steps", saved_total)))
            target_step = int(round(frac * new_total))
            sd = scheduler.state_dict()
            sd["last_epoch"] = target_step
            scheduler.load_state_dict(sd)
            scheduler_realigned = True

    return {
        "last_epoch": int(state["epoch"]),
        "best_metric": float(state["best_metric"]),
        "history": list(state.get("history", [])),
        "compat_meta": saved_meta,
        "scheduler_realigned": scheduler_realigned,
    }


def export_model_bundle(
    model: nn.Module,
    preprocess_info: dict[str, Any],
    output_dir: Path,
    metadata: dict[str, Any],
) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    backend = preprocess_info["backend"]

    if backend == "transformers":
        model.save_pretrained(output_dir, safe_serialization=True)
        if preprocess_info.get("processor") is not None:
            preprocess_info["processor"].save_pretrained(output_dir)
    elif backend == "timm":
        from safetensors.torch import save_file

        state = {k: v.detach().cpu().contiguous() for k, v in model.state_dict().items()}
        save_file(state, str(output_dir / "model.safetensors"))
    else:
        raise ValueError(f"Unsupported backend: {backend}")

    label_mappings = {
        "num_classes": int(metadata["num_classes"]),
        "class_names": list(metadata["class_names"]),
        "label2id": metadata["label2id"],
        "id2label": {str(k): v for k, v in metadata["id2label"].items()},
    }
    bundle_meta = {
        "model_key": preprocess_info["model_key"],
        "display_name": preprocess_info["display_name"],
        "model_id": preprocess_info["model_id"],
        "backend": backend,
        "revision": preprocess_info.get("revision"),
        "license": preprocess_info.get("license"),
        "image_size": int(preprocess_info["image_size"]),
        "mean": list(preprocess_info["mean"]),
        "std": list(preprocess_info["std"]),
        **label_mappings,
    }
    (output_dir / "label_mappings.json").write_text(json.dumps(label_mappings, indent=2), encoding="utf-8")
    (output_dir / "roeya_model_meta.json").write_text(json.dumps(bundle_meta, indent=2), encoding="utf-8")
    (output_dir / "training_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return output_dir


class UnifiedStyleClassifier:
    """Architecture-agnostic classifier loader & inference wrapper across all 5 study architectures."""

    def __init__(
        self,
        model: nn.Module,
        meta: dict[str, Any],
        calibration: dict[str, Any] | None = None,
        device: str | torch.device = "cpu",
    ):
        self.model = model.to(device).eval()
        self.meta = meta
        self.device = torch.device(device)
        self.calibration = calibration or {}
        self.temperature = float(self.calibration.get("temperature", 1.0))
        self.calibrated = bool(calibration and "temperature" in calibration)
        self.uncertainty_threshold = float(self.calibration.get("uncertainty_threshold", 0.45))
        self.ood_entropy_threshold = float(self.calibration.get("ood_entropy_threshold", 2.20))
        self.id2label = {int(k): v for k, v in meta["id2label"].items()}
        self.transform = build_transforms(
            img_size=int(meta["image_size"]),
            mean=list(meta["mean"]),
            std=list(meta["std"]),
            is_train=False,
        )

    @classmethod
    def from_dir(cls, model_dir: Path, device: str | torch.device = "cpu") -> "UnifiedStyleClassifier":
        meta_path = model_dir / "roeya_model_meta.json"
        if not meta_path.exists():
            raise FileNotFoundError(f"roeya_model_meta.json missing in {model_dir}")
        meta = json.loads(meta_path.read_text(encoding="utf-8"))
        backend = meta["backend"]

        if backend == "transformers":
            from transformers import AutoModelForImageClassification

            model = AutoModelForImageClassification.from_pretrained(str(model_dir))
        elif backend == "timm":
            import timm
            from safetensors.torch import load_file

            model = timm.create_model(f"hf-hub:{meta['model_id']}", pretrained=False, num_classes=int(meta["num_classes"]))
            model.load_state_dict(load_file(str(model_dir / "model.safetensors")))
        else:
            raise ValueError(f"Unsupported exported backend: {backend}")

        calib_file = model_dir / "calibration_params.json"
        calibration = json.loads(calib_file.read_text(encoding="utf-8")) if calib_file.exists() else None
        return cls(model=model, meta=meta, calibration=calibration, device=device)

    @torch.no_grad()
    def predict_logits(self, batch_tensor: torch.Tensor) -> np.ndarray:
        return forward_logits(self.model, batch_tensor.to(self.device)).float().cpu().numpy()

    @torch.no_grad()
    def predict(self, image: Image.Image, manual_override: str | None = None, top_k: int = 3) -> dict[str, Any]:
        rgb = ImageOps.exif_transpose(image).convert("RGB")
        x = self.transform(rgb).unsqueeze(0).to(self.device)
        logits = forward_logits(self.model, x).float().cpu().numpy()
        probs = softmax_np(logits, temperature=self.temperature)[0]

        top_ids = np.argsort(-probs)[:top_k]
        top_predictions = [
            {
                "dataset_style": self.id2label[int(i)],
                "frontend_style": map_dataset_style_to_frontend(self.id2label[int(i)]),
                "probability": round(float(probs[int(i)]), 4),
            }
            for i in top_ids
        ]
        entropy = float(-np.sum(np.clip(probs, 1e-8, 1.0) * np.log(np.clip(probs, 1e-8, 1.0))))
        uncertain = (not self.calibrated) or (top_predictions[0]["probability"] < self.uncertainty_threshold) or (entropy > self.ood_entropy_threshold)
        chosen_ds = map_frontend_style_to_dataset(manual_override) if manual_override else top_predictions[0]["dataset_style"]

        return {
            "model_key": self.meta["model_key"],
            "model_id": self.meta["model_id"],
            "model_version": self.meta.get("revision"),
            "backend": self.meta["backend"],
            "calibrated": self.calibrated,
            "temperature": self.temperature,
            "top1_style": top_predictions[0]["dataset_style"],
            "top1_frontend_style": top_predictions[0]["frontend_style"],
            "top1_confidence": top_predictions[0]["probability"],
            "top3_predictions": top_predictions,
            "entropy": round(entropy, 4),
            "is_uncertain": bool(uncertain),
            "final_dataset_style": chosen_ds or top_predictions[0]["dataset_style"],
            "final_frontend_style": manual_override or top_predictions[0]["frontend_style"],
            "manual_override_used": bool(manual_override),
        }


def get_dir_size_mb(path: Path) -> float:
    if not path.exists():
        return 0.0
    return round(sum(f.stat().st_size for f in path.rglob("*") if f.is_file()) / (1024 * 1024), 2)


def backup_dir_to_drive(local_dir: Path, drive_dir: Path) -> Path | None:
    if not local_dir.exists() or local_dir.resolve() == drive_dir.resolve():
        return None
    drive_dir.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(local_dir, drive_dir, dirs_exist_ok=True)
    return drive_dir


def restore_colab_artifacts_from_drive(project_root: Path, drive_root: Path) -> dict[str, bool]:
    restored = {"experiments": False, "best_style_classifier": False, "eval_reports": False}
    if project_root.resolve() == drive_root.resolve():
        return restored

    pairs = [
        ("experiments", drive_root / "models" / "experiments", project_root / "models" / "experiments", None),
        ("best_style_classifier", drive_root / "models" / "best_style_classifier", project_root / "models" / "best_style_classifier", "roeya_model_meta.json"),
        ("eval_reports", drive_root / "models" / "eval_reports", project_root / "models" / "eval_reports", None),
    ]
    for key, src, dst, marker in pairs:
        has_local = (dst / marker).exists() if marker else (dst.exists() and any(dst.iterdir()))
        has_drive = (src / marker).exists() if marker else (src.exists() and any(src.iterdir()))
        if not has_local and has_drive:
            shutil.copytree(src, dst, dirs_exist_ok=True)
            restored[key] = True
    return restored


def package_single_model_for_download(
    project_root: Path,
    model_key: str,
    zip_output_path: Path,
    include_resume_checkpoints: bool = False,
) -> Path:
    """Package one model's complete artifacts (`best_model/`, history, curves, summary, optional `.pt` checkpoints)."""
    models_dir = project_root / "models"
    exp_dir = models_dir / "experiments" / model_key
    if not exp_dir.exists():
        raise FileNotFoundError(f"Experiment directory not found: {exp_dir}")

    zip_output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_zip = zip_output_path.with_suffix(".tmp.zip")
    with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(exp_dir.rglob("*")):
            if not f.is_file():
                continue
            if not include_resume_checkpoints and f.suffix == ".pt":
                continue
            zf.write(f, arcname=str(Path("models") / f.relative_to(models_dir)))
    tmp_zip.replace(zip_output_path)
    return zip_output_path


def package_models_for_download(
    project_root: Path,
    zip_output_path: Path,
    include_all_best_models: bool = True,
) -> Path:
    models_dir = project_root / "models"
    zip_output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_zip = zip_output_path.with_suffix(".tmp.zip")

    with zipfile.ZipFile(tmp_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for folder_name in ("best_style_classifier", "eval_reports"):
            src = models_dir / folder_name
            if src.exists():
                for f in sorted(src.rglob("*")):
                    if f.is_file() and f.name != "README.txt":
                        zf.write(f, arcname=str(Path("models") / f.relative_to(models_dir)))

        exp_root = models_dir / "experiments"
        if exp_root.exists():
            for mk in STUDY_MODEL_SPECS:
                mdir = exp_root / mk
                if not mdir.exists():
                    continue
                for f in sorted(mdir.rglob("*")):
                    if not f.is_file() or f.suffix == ".pt":
                        continue
                    if not include_all_best_models and "best_model" in f.parts:
                        continue
                    zf.write(f, arcname=str(Path("models") / f.relative_to(models_dir)))

    tmp_zip.replace(zip_output_path)
    return zip_output_path


def unpack_uploaded_zips(project_root: Path) -> list[str]:
    """Extract any ROEYA model/checkpoint zip bundles placed in `models/`, project root, or `/content/`."""
    search_dirs = [project_root / "models", project_root]
    if Path("/content").is_dir():
        search_dirs.append(Path("/content"))

    unpacked = []
    seen = set()
    for d in search_dirs:
        if not d.is_dir():
            continue
        for zp in sorted(d.glob("roeya_*bundle*.zip")) + sorted(d.glob("roeya_*artifacts*.zip")):
            rp = zp.resolve()
            if rp in seen:
                continue
            seen.add(rp)
            with zipfile.ZipFile(zp, "r") as zf:
                zf.extractall(project_root)
            unpacked.append(zp.name)
    return unpacked


def unpack_models_bundle_if_present(project_root: Path) -> bool:
    return len(unpack_uploaded_zips(project_root)) > 0


def export_classifier_to_onnx(
    model: nn.Module,
    onnx_path: Path,
    img_size: int = 224,
    opset_version: int = 17,
) -> Path:
    model.eval()
    device = next(model.parameters()).device
    dummy = torch.randn(1, 3, img_size, img_size, device=device)

    class _LogitWrapper(nn.Module):
        def __init__(self, inner: nn.Module):
            super().__init__()
            self.inner = inner

        def forward(self, pixel_values: torch.Tensor) -> torch.Tensor:
            return forward_logits(self.inner, pixel_values)

    onnx_path.parent.mkdir(parents=True, exist_ok=True)
    torch.onnx.export(
        _LogitWrapper(model),
        (dummy,),
        str(onnx_path),
        input_names=["pixel_values"],
        output_names=["logits"],
        dynamic_axes={"pixel_values": {0: "batch"}, "logits": {0: "batch"}},
        opset_version=opset_version,
    )
    return onnx_path
