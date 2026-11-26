"""Shared 3-phase fine-tuning runner with Drive-optional `/content/` storage and auto Kaggle fallback."""

from __future__ import annotations

import json
import shutil
import tempfile
import time
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
import torch.nn as nn
from sklearn.metrics import accuracy_score, f1_score
from torch.utils.data import DataLoader
from torch.utils.tensorboard import SummaryWriter
from tqdm.auto import tqdm
from transformers import AutoModel, AutoProcessor, get_cosine_schedule_with_warmup

from .data_utils import (
    build_cleaned_dataset_from_raw,
    extract_zip_safely,
    invalidate_cache_dir,
    validate_cache_integrity,
)
from .eval_utils import softmax_np
from .modeling import (
    InteriorStyleDataset,
    UnifiedStyleClassifier,
    assert_no_double_rescaling,
    backup_dir_to_drive,
    build_transforms,
    export_model_bundle,
    forward_logits,
    get_dir_size_mb,
    get_param_groups,
    get_study_spec,
    load_study_model,
    load_training_checkpoint,
    package_single_model_for_download,
    retry_call,
    save_training_checkpoint,
)


def locate_or_prepare_validated_dataset(
    project_root: Path,
    drive_root: Path,
    cfg: dict[str, Any],
    in_colab: bool,
    use_google_drive: bool = False,
    auto_download_kaggle: bool = True,
) -> Path:
    """
    Locate validated `roeya-cleaned-v1` dataset. Works standalone in a fresh Colab session
    without Google Drive by checking `/content/Roeya_data/cleaned_data`, local `data/`,
    or automatically downloading from KaggleHub and applying deterministic splitting (`seed=42`).
    """
    ds_ver = cfg["project"]["dataset_version"]
    seed = int(cfg["project"]["seed"])
    ph_size = int(cfg["dataset"]["phash_size"])
    ph_thresh = int(cfg["dataset"]["phash_threshold"])
    schema_ver = str(cfg["project"].get("pipeline_schema_version", "2.0"))

    def _ok(p: Path) -> bool:
        return validate_cache_integrity(p, ds_ver, seed, ph_size, ph_thresh, schema_ver)["valid"]

    candidates = [project_root / "data" / "cleaned_data", Path("/content/Roeya_data/cleaned_data")]
    if use_google_drive:
        candidates.append(drive_root / "data" / "cleaned_data")

    for c in candidates:
        if _ok(c):
            return c
        if c.exists():
            invalidate_cache_dir(c)

    if in_colab and use_google_drive:
        drive_zip = drive_root / "data" / "cleaned_data.zip"
        if drive_zip.exists():
            extracted = extract_zip_safely(drive_zip, Path("/content/Roeya_data"))
            if _ok(extracted):
                return extracted
            invalidate_cache_dir(extracted)

    target_dir = Path("/content/Roeya_data/cleaned_data") if in_colab else (project_root / "data" / "cleaned_data")
    raw_dir = project_root / "data"
    if (raw_dir / "dataset_train").is_dir() and (raw_dir / "dataset_test").is_dir():
        return build_cleaned_dataset_from_raw(
            raw_dir, target_dir, seed=seed, phash_size=ph_size, phash_threshold=ph_thresh,
            dataset_version=ds_ver, pipeline_schema_version=schema_ver,
        )

    if not auto_download_kaggle:
        raise FileNotFoundError("Validated cleaned_data not found and auto_download_kaggle=False.")

    import kagglehub

    slug = cfg["dataset"]["kaggle_slug"]
    print(f"[AUTO DOWNLOAD] Fetching '{slug}' via KaggleHub...")
    kaggle_path = Path(retry_call(lambda: kagglehub.dataset_download(slug), label=f"kagglehub({slug})"))
    clean_dir = build_cleaned_dataset_from_raw(
        kaggle_path, target_dir, seed=seed, phash_size=ph_size, phash_threshold=ph_thresh,
        dataset_version=ds_ver, pipeline_schema_version=schema_ver,
    )
    if not _ok(clean_dir):
        raise RuntimeError("Freshly prepared dataset failed integrity validation.")
    return clean_dir


def run_mandatory_smoke_test(
    model_key: str,
    clean_data_dir: Path,
    label2id: dict[str, int],
    id2label: dict[int, str],
    cfg: dict[str, Any],
    device: torch.device,
) -> dict[str, Any]:
    """Verify actual model forward/loss/backward/param-update/save-reload parity before training."""
    model, proc_info = load_study_model(model_key, label2id, id2label, mode="partial_finetune", cfg=cfg)
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)

    ds = InteriorStyleDataset(
        clean_data_dir / "train",
        label2id,
        build_transforms(proc_info["image_size"], proc_info["mean"], proc_info["std"], is_train=True),
    )
    x, y = next(iter(DataLoader(ds, batch_size=4, shuffle=True)))
    assert_no_double_rescaling(x)

    model = model.to(device)
    x_dev, y_dev = x.to(device), y.to(device)
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=1e-4)
    loss_fn = nn.CrossEntropyLoss(label_smoothing=float(cfg["training"]["label_smoothing"]))

    tracked_before = next(p for p in model.parameters() if p.requires_grad).detach().clone()
    model.train()
    opt.zero_grad()
    logits = forward_logits(model, x_dev)
    assert logits.shape == (4, len(label2id)), f"Unexpected logits shape: {logits.shape}"
    loss = loss_fn(logits, y_dev)
    assert torch.isfinite(loss), f"Non-finite smoke loss: {loss.item()}"
    loss.backward()
    opt.step()

    tracked_after = next(p for p in model.parameters() if p.requires_grad).detach()
    assert not torch.equal(tracked_before, tracked_after), "Parameters did not update after optimizer.step()!"

    model.eval()
    with torch.no_grad():
        logits_before = forward_logits(model, x_dev).cpu()

    with tempfile.TemporaryDirectory() as tmp:
        meta = {
            "num_classes": len(label2id),
            "class_names": [id2label[i] for i in range(len(label2id))],
            "label2id": label2id,
            "id2label": id2label,
        }
        export_model_bundle(model, proc_info, Path(tmp), meta)
        reloaded = UnifiedStyleClassifier.from_dir(Path(tmp), device=device)
        with torch.no_grad():
            logits_after = torch.tensor(reloaded.predict_logits(x_dev))

    assert torch.allclose(logits_before, logits_after, atol=1e-4), "Save/reload logit mismatch!"
    summary = {
        "model_key": model_key,
        "model_id": proc_info["model_id"],
        "backend": proc_info["backend"],
        "total_params": total_params,
        "partial_trainable_params": trainable_params,
        "smoke_loss": round(float(loss.item()), 4),
    }
    del model, reloaded, opt, x, y, x_dev, y_dev, logits, logits_before, logits_after
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    return summary


@torch.no_grad()
def evaluate_split(model: nn.Module, loader: DataLoader, criterion: nn.Module, device: torch.device, use_amp: bool) -> dict[str, Any]:
    model.eval()
    total_loss = 0.0
    logits_all, targets_all = [], []
    for images, labels in tqdm(loader, desc="Val", leave=False):
        images, labels = images.to(device, non_blocking=True), labels.to(device, non_blocking=True)
        with torch.amp.autocast("cuda", dtype=torch.float16, enabled=use_amp):
            logits = forward_logits(model, images)
            loss = criterion(logits, labels)
        total_loss += loss.item() * labels.size(0)
        logits_all.append(logits.float().cpu().numpy())
        targets_all.append(labels.cpu().numpy())

    y_logits = np.concatenate(logits_all, axis=0)
    y_true = np.concatenate(targets_all, axis=0)
    y_prob = softmax_np(y_logits)
    y_pred = y_prob.argmax(axis=1)
    top3 = np.argsort(-y_prob, axis=1)[:, :3]
    return {
        "loss": float(total_loss / len(y_true)),
        "acc": float(accuracy_score(y_true, y_pred)),
        "top3_acc": float(np.mean([y_true[i] in top3[i] for i in range(len(y_true))])),
        "macro_f1": float(f1_score(y_true, y_pred, average="macro", zero_division=0)),
        "logits": y_logits,
        "targets": y_true,
    }


def _run_phase(
    model_key: str,
    phase_name: str,
    mode: str,
    epochs: int,
    backbone_lr: float,
    head_lr: float,
    clean_data_dir: Path,
    label2id: dict[str, int],
    id2label: dict[int, str],
    exp_root: Path,
    drive_exp_root: Path,
    runs_dir: Path,
    cfg: dict[str, Any],
    device: torch.device,
    use_amp: bool,
    use_google_drive: bool,
    force_rerun: bool,
) -> dict[str, Any]:
    spec = get_study_spec(model_key, cfg)
    ds_ver = cfg["project"]["dataset_version"]
    phase_dir = exp_root / phase_name
    drive_phase_dir = drive_exp_root / phase_name
    done_file = phase_dir / "completed.json"

    if use_google_drive and not phase_dir.exists() and drive_phase_dir.exists():
        shutil.copytree(drive_phase_dir, phase_dir, dirs_exist_ok=True)

    if not force_rerun and done_file.exists():
        saved = json.loads(done_file.read_text(encoding="utf-8"))
        if saved.get("dataset_version") == ds_ver and saved.get("model_revision") == spec["revision"]:
            print(f"[SKIP] {model_key}/{phase_name} already completed.")
            return saved

    phase_dir.mkdir(parents=True, exist_ok=True)
    latest_ckpt = phase_dir / "latest_checkpoint.pt"
    best_ckpt = phase_dir / "best_checkpoint.pt"

    model, proc_info = load_study_model(model_key, label2id, id2label, mode=mode, cfg=cfg)
    model = model.to(device)
    total_params = sum(p.numel() for p in model.parameters())
    trainable_params = sum(p.numel() for p in model.parameters() if p.requires_grad)

    bs = int(spec["batch_size"])
    grad_accum = int(spec["gradient_accumulation_steps"])
    num_workers = int(cfg["training"]["num_workers"])
    pin = torch.cuda.is_available()

    train_ds = InteriorStyleDataset(
        clean_data_dir / "train", label2id, build_transforms(proc_info["image_size"], proc_info["mean"], proc_info["std"], is_train=True)
    )
    val_ds = InteriorStyleDataset(
        clean_data_dir / "val", label2id, build_transforms(proc_info["image_size"], proc_info["mean"], proc_info["std"], is_train=False)
    )
    train_loader = DataLoader(train_ds, batch_size=bs, shuffle=True, num_workers=num_workers, pin_memory=pin)
    val_loader = DataLoader(val_ds, batch_size=bs, shuffle=False, num_workers=num_workers, pin_memory=pin)

    criterion = nn.CrossEntropyLoss(label_smoothing=float(cfg["training"]["label_smoothing"]))
    optimizer = torch.optim.AdamW(get_param_groups(model, backbone_lr, head_lr), weight_decay=float(cfg["training"]["weight_decay"]))
    total_steps = max(1, (len(train_loader) // grad_accum) * epochs)
    scheduler = get_cosine_schedule_with_warmup(optimizer, int(float(cfg["training"]["warmup_ratio"]) * total_steps), total_steps)
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)

    compat_meta = {
        "dataset_version": ds_ver,
        "model_key": model_key,
        "model_id": spec["model_id"],
        "model_revision": spec["revision"],
        "mode": mode,
        "label2id": label2id,
        "unfreeze_last_n": int(spec["unfreeze_last_n"]) if mode == "partial_finetune" else None,
        "batch_size": bs,
        "gradient_accumulation_steps": grad_accum,
        "total_steps": total_steps,
    }

    start_epoch, best_val_f1, history = 1, -1.0, []
    if latest_ckpt.exists() and not force_rerun:
        resumed = load_training_checkpoint(latest_ckpt, model, optimizer, scheduler, scaler, expected_compat=compat_meta, map_location=device)
        start_epoch = resumed["last_epoch"] + 1
        best_val_f1 = resumed["best_metric"]
        history = resumed["history"]
        print(f"[RESUME] {model_key}/{phase_name} from epoch {start_epoch}")

    writer = SummaryWriter(log_dir=str(runs_dir / f"{model_key}_{phase_name}"))
    patience = int(cfg["training"]["early_stopping_patience"])
    no_improve = 0
    t_start = time.time()

    try:
        for epoch in range(start_epoch, epochs + 1):
            t_ep = time.time()
            model.train()
            if torch.cuda.is_available():
                torch.cuda.reset_peak_memory_stats()
            optimizer.zero_grad(set_to_none=True)
            tr_loss, tr_correct, tr_total = 0.0, 0, 0

            for step, (images, labels) in enumerate(tqdm(train_loader, desc=f"{model_key}/{phase_name} E{epoch}/{epochs}", leave=False)):
                if epoch == 1 and step == 0:
                    assert_no_double_rescaling(images)
                images, labels = images.to(device, non_blocking=True), labels.to(device, non_blocking=True)
                with torch.amp.autocast("cuda", dtype=torch.float16, enabled=use_amp):
                    logits = forward_logits(model, images)
                    loss = criterion(logits, labels) / grad_accum
                scaler.scale(loss).backward()

                if (step + 1) % grad_accum == 0 or (step + 1) == len(train_loader):
                    scaler.unscale_(optimizer)
                    torch.nn.utils.clip_grad_norm_(model.parameters(), float(cfg["training"]["max_grad_norm"]))
                    scaler.step(optimizer)
                    scaler.update()
                    optimizer.zero_grad(set_to_none=True)
                    scheduler.step()

                tr_loss += loss.item() * grad_accum * labels.size(0)
                tr_correct += (logits.detach().argmax(dim=-1) == labels).sum().item()
                tr_total += labels.size(0)

            ep_sec = max(1e-3, time.time() - t_ep)
            throughput = tr_total / ep_sec
            val_res = evaluate_split(model, val_loader, criterion, device, use_amp)
            peak_vram = (torch.cuda.max_memory_allocated() / 1e9) if torch.cuda.is_available() else 0.0

            row = {
                "epoch": epoch,
                "train_loss": round(tr_loss / max(tr_total, 1), 4),
                "train_acc": round(tr_correct / max(tr_total, 1), 4),
                "val_loss": round(val_res["loss"], 4),
                "val_acc": round(val_res["acc"], 4),
                "val_top3_acc": round(val_res["top3_acc"], 4),
                "val_macro_f1": round(val_res["macro_f1"], 4),
                "throughput_img_s": round(throughput, 1),
                "peak_vram_gb": round(peak_vram, 2),
                "epoch_time_s": round(ep_sec, 1),
            }
            history.append(row)
            writer.add_scalars("Loss", {"train": row["train_loss"], "val": row["val_loss"]}, epoch)
            writer.add_scalars("Val", {"acc": row["val_acc"], "macro_f1": row["val_macro_f1"]}, epoch)

            is_best = val_res["macro_f1"] > best_val_f1
            if is_best:
                best_val_f1 = val_res["macro_f1"]
                no_improve = 0
                save_training_checkpoint(best_ckpt, model, optimizer, scheduler, scaler, epoch, best_val_f1, history, compat_meta)
            else:
                no_improve += 1

            save_training_checkpoint(latest_ckpt, model, optimizer, scheduler, scaler, epoch, best_val_f1, history, compat_meta)
            if use_google_drive:
                backup_dir_to_drive(phase_dir, drive_phase_dir)

            print(f"[{model_key}/{phase_name} E{epoch:02d}] tr_acc={row['train_acc']:.4f} val_acc={row['val_acc']:.4f} val_f1={row['val_macro_f1']:.4f} | {throughput:.1f} img/s | VRAM={peak_vram:.2f}GB {'*BEST*' if is_best else ''}")
            if no_improve >= patience:
                print(f"Early stopping {model_key}/{phase_name} at epoch {epoch}.")
                break
    except torch.cuda.OutOfMemoryError:
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
        raise RuntimeError(f"CUDA OOM on {model_key}. Reduce `batch_size` (e.g. 8) and raise `gradient_accumulation_steps` (e.g. 4), then re-run to resume.")
    finally:
        writer.close()

    load_training_checkpoint(best_ckpt, model, map_location=device)
    best_val = evaluate_split(model, val_loader, criterion, device, use_amp)
    np.savez_compressed(phase_dir / "val_predictions.npz", val_logits=best_val["logits"], val_targets=best_val["targets"])

    result = {
        "model_key": model_key,
        "phase_name": phase_name,
        "mode": mode,
        "model_id": spec["model_id"],
        "model_revision": spec["revision"],
        "dataset_version": ds_ver,
        "total_params": total_params,
        "trainable_params": trainable_params,
        "best_val_acc": round(best_val["acc"], 4),
        "best_val_top3_acc": round(best_val["top3_acc"], 4),
        "best_val_macro_f1": round(best_val["macro_f1"], 4),
        "peak_vram_gb": round(float(max((r["peak_vram_gb"] for r in history), default=0.0)), 2),
        "mean_throughput_img_s": round(float(np.mean([r["throughput_img_s"] for r in history])), 1) if history else 0.0,
        "train_time_min": round((time.time() - t_start) / 60.0, 2),
        "epochs_run": len(history),
        "history": history,
        "best_checkpoint": str(best_ckpt),
    }
    pd.DataFrame(history).to_csv(phase_dir / "history.csv", index=False)
    done_file.write_text(json.dumps(result, indent=2), encoding="utf-8")
    if use_google_drive:
        backup_dir_to_drive(phase_dir, drive_phase_dir)

    del model, optimizer, scheduler
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    return result


def run_model_study_notebook(
    model_key: str,
    cfg: dict[str, Any],
    project_root: Path,
    drive_root: Path,
    device: torch.device,
    in_colab: bool,
    use_google_drive: bool = False,
    force_rerun: bool = False,
    enable_phase3_override: bool | None = None,
    include_resume_checkpoints_in_zip: bool = False,
) -> dict[str, Any]:
    spec = get_study_spec(model_key, cfg)
    clean_data_dir = locate_or_prepare_validated_dataset(
        project_root, drive_root, cfg, in_colab=in_colab, use_google_drive=use_google_drive, auto_download_kaggle=True
    )
    class_names = json.loads((clean_data_dir / "class_names.json").read_text(encoding="utf-8"))
    label2id = {c: i for i, c in enumerate(class_names)}
    id2label = {i: c for i, c in enumerate(class_names)}

    exp_root = project_root / cfg["paths"]["experiments_root"] / model_key
    drive_exp_root = drive_root / cfg["paths"]["experiments_root"] / model_key
    runs_dir = project_root / "runs"
    exp_root.mkdir(parents=True, exist_ok=True)
    runs_dir.mkdir(parents=True, exist_ok=True)

    use_amp = bool(cfg["training"]["use_amp"]) and torch.cuda.is_available()

    print(f"=== {spec['display_name']} ({spec['model_id']} @ {spec['revision'][:8]}, license={spec['license']}) ===")
    smoke = run_mandatory_smoke_test(model_key, clean_data_dir, label2id, id2label, cfg, device)
    print("Mandatory Smoke Test PASSED:", json.dumps(smoke))

    phase_results: dict[str, Any] = {}

    if spec.get("supports_zero_shot", False):
        zs_dir = exp_root / "zero_shot"
        zs_done = zs_dir / "completed.json"
        if not force_rerun and zs_done.exists():
            phase_results["zero_shot"] = json.loads(zs_done.read_text(encoding="utf-8"))
        else:
            zs_dir.mkdir(parents=True, exist_ok=True)
            zs_proc = retry_call(lambda: AutoProcessor.from_pretrained(spec["model_id"], revision=spec["revision"]), label="ZS Processor")
            zs_model = retry_call(lambda: AutoModel.from_pretrained(spec["model_id"], revision=spec["revision"]), label="ZS Model").to(device).eval()
            val_ds = InteriorStyleDataset(
                clean_data_dir / "val", label2id, build_transforms(spec["image_size"], spec["mean"], spec["std"], is_train=False)
            )
            val_loader = DataLoader(val_ds, batch_size=int(spec["batch_size"]), shuffle=False, num_workers=int(cfg["training"]["num_workers"]))
            prompts = [f"a photograph of a {c.replace('-', ' ')} interior design room" for c in class_names]
            txt_in = zs_proc(text=prompts, padding="max_length", return_tensors="pt").to(device)
            with torch.no_grad():
                tf = zs_model.get_text_features(**txt_in)
                tf = tf / tf.norm(dim=-1, keepdim=True)
            logits_all, targets_all = [], []
            with torch.no_grad():
                for imgs, lbls in tqdm(val_loader, desc="Zero-Shot Val", leave=False):
                    imf = zs_model.get_image_features(pixel_values=imgs.to(device))
                    imf = imf / imf.norm(dim=-1, keepdim=True)
                    logits_all.append(((imf @ tf.T).float() * 10.0).cpu().numpy())
                    targets_all.append(lbls.numpy())
            y_logits = np.concatenate(logits_all, axis=0)
            y_true = np.concatenate(targets_all, axis=0)
            y_prob = softmax_np(y_logits)
            y_pred = y_prob.argmax(axis=1)
            top3 = np.argsort(-y_prob, axis=1)[:, :3]
            np.savez_compressed(zs_dir / "val_predictions.npz", val_logits=y_logits, val_targets=y_true)
            zs_res = {
                "model_key": model_key,
                "phase_name": "zero_shot",
                "mode": "zero_shot",
                "best_val_acc": round(float(accuracy_score(y_true, y_pred)), 4),
                "best_val_top3_acc": round(float(np.mean([y_true[i] in top3[i] for i in range(len(y_true))])), 4),
                "best_val_macro_f1": round(float(f1_score(y_true, y_pred, average="macro", zero_division=0)), 4),
            }
            zs_done.write_text(json.dumps(zs_res, indent=2), encoding="utf-8")
            phase_results["zero_shot"] = zs_res
            del zs_model
            if torch.cuda.is_available():
                torch.cuda.empty_cache()

    phases_cfg = cfg["training"]["phases"]
    if phases_cfg["phase1_frozen_head"]["enabled"]:
        phase_results["phase1_frozen_head"] = _run_phase(
            model_key, "phase1_frozen_head", "frozen_head", int(phases_cfg["phase1_frozen_head"]["max_epochs"]),
            0.0, float(spec["phase1_head_lr"]), clean_data_dir, label2id, id2label,
            exp_root, drive_exp_root, runs_dir, cfg, device, use_amp, use_google_drive, force_rerun,
        )

    if phases_cfg["phase2_partial_finetune"]["enabled"]:
        phase_results["phase2_partial_finetune"] = _run_phase(
            model_key, "phase2_partial_finetune", "partial_finetune", int(phases_cfg["phase2_partial_finetune"]["max_epochs"]),
            float(spec["phase2_backbone_lr"]), float(spec["phase2_head_lr"]), clean_data_dir, label2id, id2label,
            exp_root, drive_exp_root, runs_dir, cfg, device, use_amp, use_google_drive, force_rerun,
        )

    run_p3 = enable_phase3_override if enable_phase3_override is not None else bool(phases_cfg["phase3_full_finetune"]["enabled"])
    if run_p3:
        phase_results["phase3_full_finetune"] = _run_phase(
            model_key, "phase3_full_finetune", "full_finetune", int(phases_cfg["phase3_full_finetune"]["max_epochs"]),
            float(spec["phase3_backbone_lr"]), float(spec["phase3_head_lr"]), clean_data_dir, label2id, id2label,
            exp_root, drive_exp_root, runs_dir, cfg, device, use_amp, use_google_drive, force_rerun,
        )

    trained_phases = [v for k, v in phase_results.items() if k != "zero_shot" and Path(v.get("best_checkpoint", "")).exists()]
    best_phase = max(trained_phases, key=lambda r: r["best_val_macro_f1"])
    best_model, proc_info = load_study_model(model_key, label2id, id2label, mode=best_phase["mode"], cfg=cfg)
    load_training_checkpoint(Path(best_phase["best_checkpoint"]), best_model, map_location="cpu")

    best_export_dir = exp_root / "best_model"
    export_meta = {
        "model_key": model_key,
        "display_name": spec["display_name"],
        "model_id": spec["model_id"],
        "model_revision": spec["revision"],
        "license": spec["license"],
        "selected_phase": best_phase["phase_name"],
        "mode": best_phase["mode"],
        "dataset_version": cfg["project"]["dataset_version"],
        "best_val_acc": best_phase["best_val_acc"],
        "best_val_top3_acc": best_phase["best_val_top3_acc"],
        "best_val_macro_f1": best_phase["best_val_macro_f1"],
        "total_params": best_phase["total_params"],
        "trainable_params": best_phase["trainable_params"],
        "peak_vram_gb": best_phase["peak_vram_gb"],
        "mean_throughput_img_s": best_phase["mean_throughput_img_s"],
        "total_train_time_min": round(sum(float(v.get("train_time_min", 0.0)) for v in trained_phases), 2),
        "num_classes": len(class_names),
        "class_names": class_names,
        "label2id": label2id,
        "id2label": id2label,
    }
    export_model_bundle(best_model, proc_info, best_export_dir, export_meta)
    shutil.copy2(Path(best_phase["best_checkpoint"]).parent / "val_predictions.npz", best_export_dir / "val_predictions.npz")
    export_meta["model_size_mb"] = get_dir_size_mb(best_export_dir)
    (best_export_dir / "training_metadata.json").write_text(json.dumps(export_meta, indent=2), encoding="utf-8")

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.2))
    for p in trained_phases:
        hdf = pd.DataFrame(p["history"])
        axes[0].plot(hdf["epoch"], hdf["val_acc"], marker="o", label=p["phase_name"])
        axes[1].plot(hdf["epoch"], hdf["val_macro_f1"], marker="s", label=p["phase_name"])
    axes[0].set_title(f"{spec['display_name']} — Val Accuracy"); axes[0].legend()
    axes[1].set_title(f"{spec['display_name']} — Val Macro-F1"); axes[1].legend()
    plt.tight_layout()
    plt.savefig(exp_root / "learning_curves.png", dpi=150)
    plt.show()

    summary = {
        **export_meta,
        "phases": {k: {m: v.get(m) for m in ("best_val_acc", "best_val_top3_acc", "best_val_macro_f1", "train_time_min", "peak_vram_gb", "mean_throughput_img_s")} for k, v in phase_results.items()},
        "exported_dir": str(best_export_dir),
    }
    (exp_root / "experiment_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")

    # Package portable ZIP for local download / transfer to Notebook 07 without Google Drive
    zip_path = project_root / "models" / f"roeya_{model_key}_artifacts_bundle.zip"
    package_single_model_for_download(
        project_root, model_key, zip_path, include_resume_checkpoints=include_resume_checkpoints_in_zip
    )
    summary["artifact_zip"] = str(zip_path)
    summary["artifact_zip_mb"] = round(zip_path.stat().st_size / (1024 * 1024), 2)

    if use_google_drive:
        backup_dir_to_drive(exp_root, drive_exp_root)
        backup_dir_to_drive(runs_dir, drive_root / "runs")
    return summary
