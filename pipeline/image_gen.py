"""Free-quota Cloudflare Workers AI image generation client with strict session Neuron & request caps."""

from __future__ import annotations

import base64
import io
import logging
import time
from pathlib import Path
from typing import Any

import requests
from PIL import Image

from .config import resolve_secret

logger = logging.getLogger(__name__)

FREE_CF_IMAGE_MODELS: set[str] = {
    "@cf/black-forest-labs/flux-2-klein-4b",
    "@cf/black-forest-labs/flux-2-klein-9b",
}

APPROX_NEURONS: dict[str, int] = {
    "@cf/black-forest-labs/flux-2-klein-4b": 110,
    "@cf/black-forest-labs/flux-2-klein-9b": 1364,
}


class FreeCloudflareImageClient:
    """
    Calls Cloudflare Workers AI FLUX.2 Klein 4B (economic default) or 9B (quality option).
    Enforces strict session request & Neuron budgets well below the 10,000 Neurons/day free tier
    to prevent accidental over-quota usage.
    """

    API_BASE = "https://api.cloudflare.com/client/v4/accounts"

    def __init__(
        self,
        model_id: str = "@cf/black-forest-labs/flux-2-klein-4b",
        width: int = 768,
        height: int = 768,
        timeout_seconds: int = 90,
        max_retries: int = 1,
        max_requests_per_session: int = 8,
        max_neurons_per_session: int = 2000,
    ):
        if model_id not in FREE_CF_IMAGE_MODELS:
            raise ValueError(f"Model '{model_id}' is not in FREE_CF_IMAGE_MODELS.")
        self.model_id = model_id
        self.width = max(256, min(1024, (int(width) // 8) * 8))
        self.height = max(256, min(1024, (int(height) // 8) * 8))
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self.max_requests_per_session = int(max_requests_per_session)
        # Hard-cap below daily 10,000 free-tier Neurons so paid billing is never triggered
        self.max_neurons_per_session = min(9000, int(max_neurons_per_session))
        self.requests_used_session = 0
        self.neurons_used_session = 0

    def is_configured(self) -> bool:
        acc = resolve_secret("CLOUDFLARE_ACCOUNT_ID")
        tok = resolve_secret("CLOUDFLARE_API_TOKEN")
        return bool(acc and tok and not acc.startswith(("YOUR_", "<")) and not tok.startswith(("YOUR_", "<")))

    def generate(
        self,
        prompt: str,
        reference_images: list[Image.Image] | None = None,
        save_path: Path | None = None,
    ) -> dict[str, Any]:
        t0 = time.time()
        est_neurons = APPROX_NEURONS.get(self.model_id, 200)

        if self.requests_used_session >= self.max_requests_per_session:
            return {
                "status": "budget_limit_reached",
                "provider": "cloudflare",
                "model": self.model_id,
                "error": f"Session request cap reached ({self.max_requests_per_session}).",
                "image": None,
                "latency_s": 0.0,
                "estimated_neurons": 0,
            }

        if self.neurons_used_session + est_neurons > self.max_neurons_per_session:
            return {
                "status": "budget_limit_reached",
                "provider": "cloudflare",
                "model": self.model_id,
                "error": f"Session Neuron budget ({self.max_neurons_per_session}) would be exceeded.",
                "image": None,
                "latency_s": 0.0,
                "estimated_neurons": 0,
            }

        acc_id = resolve_secret("CLOUDFLARE_ACCOUNT_ID")
        token = resolve_secret("CLOUDFLARE_API_TOKEN")
        if not self.is_configured():
            return {
                "status": "not_configured",
                "provider": "cloudflare",
                "model": self.model_id,
                "error": "CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN are required.",
                "image": None,
                "latency_s": round(time.time() - t0, 2),
                "estimated_neurons": 0,
            }

        url = f"{self.API_BASE}/{acc_id}/ai/run/{self.model_id}"
        headers = {"Authorization": f"Bearer {token}"}
        files: dict[str, Any] = {
            "prompt": (None, prompt[:2000]),
            "width": (None, str(self.width)),
            "height": (None, str(self.height)),
        }
        for idx, img in enumerate((reference_images or [])[:4]):
            buf = io.BytesIO()
            img.convert("RGB").save(buf, format="JPEG", quality=90)
            files[f"input_image_{idx}"] = (f"ref_{idx}.jpg", buf.getvalue(), "image/jpeg")

        last_err = ""
        for attempt in range(self.max_retries + 1):
            try:
                resp = requests.post(url, headers=headers, files=files, timeout=self.timeout_seconds)
                if resp.status_code in (401, 403):
                    return {
                        "status": "auth_error",
                        "provider": "cloudflare",
                        "model": self.model_id,
                        "error": f"HTTP {resp.status_code}: invalid Cloudflare credentials or Workers AI permission.",
                        "image": None,
                        "latency_s": round(time.time() - t0, 2),
                        "estimated_neurons": 0,
                    }
                if resp.status_code == 429:
                    return {
                        "status": "quota_exhausted",
                        "provider": "cloudflare",
                        "model": self.model_id,
                        "error": "HTTP 429: Cloudflare daily 10,000 free Neurons quota exhausted.",
                        "image": None,
                        "latency_s": round(time.time() - t0, 2),
                        "estimated_neurons": 0,
                    }
                if resp.status_code >= 500 and attempt < self.max_retries:
                    time.sleep(2)
                    continue
                resp.raise_for_status()
                payload = resp.json()
                img_b64 = payload.get("result", {}).get("image")
                if not img_b64:
                    return {
                        "status": "invalid_response",
                        "provider": "cloudflare",
                        "model": self.model_id,
                        "error": f"Missing result.image: {payload.get('errors')}",
                        "image": None,
                        "latency_s": round(time.time() - t0, 2),
                        "estimated_neurons": 0,
                    }
                image = Image.open(io.BytesIO(base64.b64decode(img_b64))).convert("RGB")
                if save_path is not None:
                    save_path.parent.mkdir(parents=True, exist_ok=True)
                    image.save(save_path)
                self.requests_used_session += 1
                self.neurons_used_session += est_neurons
                return {
                    "status": "success",
                    "provider": "cloudflare",
                    "model": self.model_id,
                    "image": image,
                    "save_path": str(save_path) if save_path else None,
                    "latency_s": round(time.time() - t0, 2),
                    "estimated_neurons": est_neurons,
                    "session_requests_total": self.requests_used_session,
                    "session_neurons_total": self.neurons_used_session,
                }
            except Exception as exc:
                last_err = str(exc)
                if attempt < self.max_retries:
                    time.sleep(2)

        return {
            "status": "failed",
            "provider": "cloudflare",
            "model": self.model_id,
            "error": last_err,
            "image": None,
            "latency_s": round(time.time() - t0, 2),
            "estimated_neurons": 0,
        }
