"""Classification metrics, ECE calibration, validation temperature scaling, and OOD analysis."""

from __future__ import annotations

from typing import Any

import numpy as np
import torch
import torch.nn as nn
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)


def softmax_np(logits: np.ndarray, temperature: float = 1.0) -> np.ndarray:
    scaled = logits / max(float(temperature), 1e-4)
    shifted = scaled - np.max(scaled, axis=-1, keepdims=True)
    exp_v = np.exp(shifted)
    return exp_v / np.sum(exp_v, axis=-1, keepdims=True)


def compute_ece(y_true: np.ndarray, y_prob: np.ndarray, n_bins: int = 10) -> dict[str, Any]:
    """Compute Expected Calibration Error (ECE) and per-bin stats for reliability diagrams."""
    y_true = np.asarray(y_true)
    y_prob = np.asarray(y_prob)
    y_pred = y_prob.argmax(axis=1)
    y_conf = y_prob.max(axis=1)

    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    bin_rows = []
    for b0, b1 in zip(bins[:-1], bins[1:]):
        mask = (y_conf > b0) & (y_conf <= b1) if b0 > 0 else (y_conf >= b0) & (y_conf <= b1)
        count = int(mask.sum())
        if count > 0:
            acc_b = float((y_pred[mask] == y_true[mask]).mean())
            conf_b = float(y_conf[mask].mean())
            ece += (count / len(y_true)) * abs(acc_b - conf_b)
            bin_rows.append({"bin_low": float(b0), "bin_high": float(b1), "count": count, "acc": acc_b, "conf": conf_b})
        else:
            bin_rows.append({"bin_low": float(b0), "bin_high": float(b1), "count": 0, "acc": None, "conf": None})

    return {"ece": float(ece), "bins": bin_rows}


class TemperatureScaler(nn.Module):
    """Post-hoc temperature scaling fitted strictly on validation logits (never test)."""

    def __init__(self, init_temp: float = 1.0):
        super().__init__()
        self.log_temp = nn.Parameter(torch.tensor([np.log(init_temp)], dtype=torch.float32))

    @property
    def temperature(self) -> float:
        return float(torch.exp(self.log_temp).item())

    def fit(self, val_logits: np.ndarray, val_labels: np.ndarray, max_iter: int = 100) -> float:
        logits_t = torch.tensor(val_logits, dtype=torch.float32)
        labels_t = torch.tensor(val_labels, dtype=torch.long)
        nll = nn.CrossEntropyLoss()
        optimizer = torch.optim.LBFGS([self.log_temp], lr=0.05, max_iter=max_iter)

        def closure():
            optimizer.zero_grad()
            temp = torch.exp(self.log_temp)
            loss = nll(logits_t / temp, labels_t)
            loss.backward()
            return loss

        optimizer.step(closure)
        return self.temperature

    def apply(self, logits: np.ndarray) -> np.ndarray:
        return softmax_np(logits, temperature=self.temperature)


def compute_classification_metrics(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    class_names: list[str],
    top_k_confused: int = 10,
) -> dict[str, Any]:
    y_true = np.asarray(y_true)
    y_prob = np.asarray(y_prob)
    y_pred = y_prob.argmax(axis=1)
    top3_idx = np.argsort(-y_prob, axis=1)[:, :3]
    top3_acc = float(np.mean([y_true[i] in top3_idx[i] for i in range(len(y_true))]))

    cm = confusion_matrix(y_true, y_pred, labels=list(range(len(class_names))))
    row_sums = cm.sum(axis=1, keepdims=True)
    cm_norm = np.divide(cm.astype(float), np.maximum(row_sums, 1))

    confused_pairs = []
    for i in range(len(class_names)):
        for j in range(len(class_names)):
            if i != j and cm[i, j] > 0:
                confused_pairs.append({
                    "true_style": class_names[i],
                    "predicted_as": class_names[j],
                    "count": int(cm[i, j]),
                    "rate": round(float(cm_norm[i, j]), 4),
                })
    confused_pairs.sort(key=lambda r: r["count"], reverse=True)

    report = classification_report(
        y_true, y_pred, labels=list(range(len(class_names))), target_names=class_names, output_dict=True, zero_division=0
    )
    ece_info = compute_ece(y_true, y_prob)

    return {
        "top1_accuracy": float(accuracy_score(y_true, y_pred)),
        "top3_accuracy": top3_acc,
        "macro_f1": float(f1_score(y_true, y_pred, average="macro", zero_division=0)),
        "weighted_f1": float(f1_score(y_true, y_pred, average="weighted", zero_division=0)),
        "macro_precision": float(precision_score(y_true, y_pred, average="macro", zero_division=0)),
        "macro_recall": float(recall_score(y_true, y_pred, average="macro", zero_division=0)),
        "ece": ece_info["ece"],
        "ece_bins": ece_info["bins"],
        "confusion_matrix": cm.tolist(),
        "confusion_matrix_normalized": cm_norm.tolist(),
        "top_confused_pairs": confused_pairs[:top_k_confused],
        "per_class_report": {c: report[c] for c in class_names},
    }


def evaluate_confidence_thresholds(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    thresholds: tuple[float, ...] = (0.30, 0.45, 0.60, 0.75),
) -> list[dict[str, float]]:
    """Measure selective accuracy vs coverage when deferring low-confidence predictions."""
    y_pred = y_prob.argmax(axis=1)
    y_conf = y_prob.max(axis=1)
    rows = []
    for thr in thresholds:
        keep = y_conf >= thr
        cov = float(keep.mean())
        acc = float((y_pred[keep] == y_true[keep]).mean()) if keep.any() else 0.0
        rows.append({"threshold": thr, "coverage": round(cov, 4), "selective_accuracy": round(acc, 4)})
    return rows


def evaluate_ood_rejection(id_probs: np.ndarray, ood_probs: np.ndarray) -> dict[str, Any]:
    """Evaluate out-of-distribution rejection using Max Softmax Prob (MSP) & predictive entropy."""
    if len(ood_probs) == 0:
        return {"ood_samples": 0, "auroc_msp": None, "auroc_entropy": None}

    id_msp = id_probs.max(axis=1)
    ood_msp = ood_probs.max(axis=1)
    y_is_id = np.concatenate([np.ones(len(id_probs)), np.zeros(len(ood_probs))])
    scores_msp = np.concatenate([id_msp, ood_msp])

    def _entropy(p: np.ndarray) -> np.ndarray:
        p_clip = np.clip(p, 1e-8, 1.0)
        return -np.sum(p_clip * np.log(p_clip), axis=1)

    id_ent = _entropy(id_probs)
    ood_ent = _entropy(ood_probs)
    # Higher score = more in-distribution -> negate entropy
    scores_neg_ent = -np.concatenate([id_ent, ood_ent])

    return {
        "id_samples": int(len(id_probs)),
        "ood_samples": int(len(ood_probs)),
        "id_mean_msp": round(float(id_msp.mean()), 4),
        "ood_mean_msp": round(float(ood_msp.mean()), 4),
        "id_mean_entropy": round(float(id_ent.mean()), 4),
        "ood_mean_entropy": round(float(ood_ent.mean()), 4),
        "auroc_msp": round(float(roc_auc_score(y_is_id, scores_msp)), 4),
        "auroc_entropy": round(float(roc_auc_score(y_is_id, scores_neg_ent)), 4),
    }
