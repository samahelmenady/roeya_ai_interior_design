"""Provider-independent FREE-only multimodal LLM client with live pricing verification, quotas, caching, and fallback."""

from __future__ import annotations

import base64
import hashlib
import io
import json
import logging
import time
from pathlib import Path
from typing import Any

import requests
from PIL import Image
from pydantic import BaseModel, Field, field_validator

from .config import resolve_secret

logger = logging.getLogger(__name__)

FREE_OPENROUTER_MODELS: set[str] = {
    "nvidia/nemotron-3.5-super-vl:free",
    "inclusionai/ling-3.2-flash:free",
    "google/gemma-4-26b-a4b-it:free",
    "google/gemma-4-31b-it:free",
}

FREE_GEMINI_MODELS: set[str] = {
    "gemini-2.5-flash",
    "gemini-2.0-flash",
}


class ColorSwatch(BaseModel):
    name: str
    hex: str = Field(default="#C4A07D")
    usage: str = Field(default="Accent")


class MaterialSpec(BaseModel):
    name: str
    usage: str = Field(default="Primary finish")


class DesignReasoningOutput(BaseModel):
    detected_room_type: str = Field(default="living room")
    space_condition: str = Field(default="furnished interior space")
    observed_materials: list[str] = Field(default_factory=list)
    observed_lighting: str = Field(default="natural ambient lighting")
    spatial_constraints: str = Field(default="")
    design_brief: str
    concept_summary: str
    style_direction: str
    mood: str
    color_palette: list[ColorSwatch] = Field(default_factory=list)
    materials: list[MaterialSpec] = Field(default_factory=list)
    furniture_suggestions: list[str] = Field(default_factory=list)
    lighting_suggestions: list[str] = Field(default_factory=list)
    layout_suggestions: list[str] = Field(default_factory=list)
    image_generation_prompt: str
    negative_prompt: str = Field(default="")

    @field_validator("image_generation_prompt")
    @classmethod
    def _prompt_non_empty(cls, v: str) -> str:
        if not v or not v.strip():
            raise ValueError("image_generation_prompt cannot be empty")
        return v.strip()


def _pil_to_data_uri(image: Image.Image, max_side: int = 768) -> str:
    img = image.convert("RGB")
    img.thumbnail((max_side, max_side))
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=85)
    b64 = base64.b64encode(buf.getvalue()).decode("utf-8")
    return f"data:image/jpeg;base64,{b64}"


def _extract_json_block(text: str) -> dict[str, Any]:
    cleaned = text.strip()
    if cleaned.startswith("```"):
        cleaned = cleaned.split("\n", 1)[-1]
        if cleaned.endswith("```"):
            cleaned = cleaned.rsplit("```", 1)[0]
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start != -1 and end != -1 and end > start:
        cleaned = cleaned[start : end + 1]
    return json.loads(cleaned)


def build_deterministic_fallback(
    style: str,
    user_prefs: dict[str, Any],
    scene_notes: dict[str, Any] | None = None,
) -> DesignReasoningOutput:
    scene_notes = scene_notes or {}
    room = user_prefs.get("space_type") or scene_notes.get("room_type") or "living room"
    colors = user_prefs.get("preferred_colors") or "warm ivory, sand beige, charcoal accents"
    avoid = user_prefs.get("colors_to_avoid") or ""
    mats = user_prefs.get("materials") or ", ".join(scene_notes.get("materials", [])) or "natural oak wood, linen, matte stone"
    lighting = user_prefs.get("lighting") or scene_notes.get("lighting") or "warm layered ambient and natural daylight"
    furniture = user_prefs.get("furniture") or "ergonomic seating, sculptural coffee table, built-in storage"
    mood = user_prefs.get("mood") or "balanced, serene, inviting"
    style_clean = style.replace("-", " ").title()

    prompt = (
        f"Photorealistic {style_clean} {room} interior design, {mood} atmosphere, "
        f"color palette featuring {colors}, materials of {mats}, furniture including {furniture}, "
        f"lighting with {lighting}, wide-angle architectural photography, realistic proportions, no people, no watermark"
    )
    neg = (
        "distorted furniture, unrealistic proportions, cluttered layout, warped perspective, "
        "blurry, text, watermark, people" + (f", {avoid}" if avoid else "")
    )

    return DesignReasoningOutput(
        detected_room_type=room,
        space_condition=scene_notes.get("condition", "ready for redesign"),
        observed_materials=[m.strip() for m in mats.split(",") if m.strip()][:4],
        observed_lighting=lighting,
        spatial_constraints=user_prefs.get("constraints", ""),
        design_brief=f"{style_clean} {room} concept tailored to user requirements and spatial context.",
        concept_summary=f"Cohesive {style_clean} direction emphasizing {colors} and {mats}.",
        style_direction=style_clean,
        mood=mood,
        color_palette=[ColorSwatch(name=c.strip(), hex="#C4A07D", usage="Palette accent") for c in colors.split(",")[:3] if c.strip()],
        materials=[MaterialSpec(name=m.strip(), usage="Interior finish") for m in mats.split(",")[:3] if m.strip()],
        furniture_suggestions=[f.strip() for f in furniture.split(",") if f.strip()],
        lighting_suggestions=[lighting],
        layout_suggestions=["Maintain clear circulation paths and balanced focal zone."],
        image_generation_prompt=prompt,
        negative_prompt=neg,
    )


class FreeMultimodalClient:
    """Zero-cost multimodal VLM & reasoning client with live OpenRouter pricing check & session quota."""

    OPENROUTER_ENDPOINT = "https://openrouter.ai/api/v1/chat/completions"
    OPENROUTER_MODELS_ENDPOINT = "https://openrouter.ai/api/v1/models"

    def __init__(
        self,
        provider: str = "openrouter",
        openrouter_model: str = "nvidia/nemotron-3.5-super-vl:free",
        gemini_model: str = "gemini-2.5-flash",
        timeout_seconds: int = 45,
        max_retries: int = 2,
        max_requests_per_session: int = 15,
        verify_live_pricing: bool = True,
        cache_dir: Path | None = None,
    ):
        self.provider = provider.lower().strip()
        if openrouter_model not in FREE_OPENROUTER_MODELS:
            raise ValueError(f"Model '{openrouter_model}' is not in FREE_OPENROUTER_MODELS. Paid models are forbidden.")
        if gemini_model not in FREE_GEMINI_MODELS:
            raise ValueError(f"Model '{gemini_model}' is not in FREE_GEMINI_MODELS. Paid models are forbidden.")

        self.openrouter_model = openrouter_model
        self.gemini_model = gemini_model
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self.max_requests_per_session = int(max_requests_per_session)
        self.verify_live_pricing = verify_live_pricing
        self.requests_used_session = 0
        self._verified_free_models: set[str] = set()
        self.cache_dir = cache_dir
        if self.cache_dir is not None:
            self.cache_dir.mkdir(parents=True, exist_ok=True)

    def verify_openrouter_free_pricing(self, model_id: str) -> bool:
        """Query OpenRouter public models list once per session to confirm prompt & completion price == 0."""
        if not self.verify_live_pricing or model_id in self._verified_free_models:
            return True
        resp = requests.get(self.OPENROUTER_MODELS_ENDPOINT, timeout=15)
        resp.raise_for_status()
        models = resp.json().get("data", [])
        match = next((m for m in models if m.get("id") == model_id), None)
        if match is None:
            raise RuntimeError(f"OpenRouter model '{model_id}' not found in live catalog.")
        pricing = match.get("pricing", {})
        if float(pricing.get("prompt", 1)) != 0.0 or float(pricing.get("completion", 1)) != 0.0:
            raise ValueError(f"OpenRouter model '{model_id}' is NOT free (pricing={pricing}). Request blocked.")
        self._verified_free_models.add(model_id)
        return True

    def _cache_key(self, prompt_text: str, image_hashes: list[str], model_tag: str) -> str:
        raw = json.dumps({"model": model_tag, "prompt": prompt_text, "imgs": image_hashes}, sort_keys=True)
        return hashlib.sha256(raw.encode("utf-8")).hexdigest()

    def _read_cache(self, key: str) -> dict[str, Any] | None:
        if self.cache_dir is None:
            return None
        path = self.cache_dir / f"{key}.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None

    def _write_cache(self, key: str, payload: dict[str, Any]) -> None:
        if self.cache_dir is not None:
            (self.cache_dir / f"{key}.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def _call_openrouter(self, prompt_text: str, images: list[Image.Image]) -> str:
        api_key = resolve_secret("OPENROUTER_API_KEY")
        if not api_key:
            raise RuntimeError("OPENROUTER_API_KEY is not configured.")
        self.verify_openrouter_free_pricing(self.openrouter_model)

        content: list[dict[str, Any]] = [{"type": "text", "text": prompt_text}]
        for img in images:
            content.append({"type": "image_url", "image_url": {"url": _pil_to_data_uri(img)}})

        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "HTTP-Referer": "https://github.com/roeya-ai",
            "X-Title": "ROEYA Interior Design Assistant",
        }
        body = {
            "model": self.openrouter_model,
            "messages": [{"role": "user", "content": content}],
            "response_format": {"type": "json_object"},
            "temperature": 0.3,
            "max_tokens": 900,
        }

        last_exc: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                resp = requests.post(self.OPENROUTER_ENDPOINT, headers=headers, json=body, timeout=self.timeout_seconds)
                if resp.status_code == 429:
                    time.sleep(2 ** attempt)
                    continue
                resp.raise_for_status()
                return resp.json()["choices"][0]["message"]["content"]
            except Exception as exc:
                last_exc = exc
                if attempt < self.max_retries:
                    time.sleep(1.5 * (attempt + 1))
        raise RuntimeError(f"OpenRouter request failed: {last_exc}")

    def _call_gemini_free(self, prompt_text: str, images: list[Image.Image]) -> str:
        api_key = resolve_secret("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("GEMINI_API_KEY is not configured.")
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=api_key)
        parts: list[Any] = [prompt_text]
        for img in images:
            buf = io.BytesIO()
            img.convert("RGB").save(buf, format="JPEG", quality=85)
            parts.append(types.Part.from_bytes(data=buf.getvalue(), mime_type="image/jpeg"))

        resp = client.models.generate_content(
            model=self.gemini_model,
            contents=parts,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                http_options=types.HttpOptions(timeout=self.timeout_seconds),
            ),
        )
        return (resp.text or "").strip()

    def generate_structured_reasoning(
        self,
        prompt_text: str,
        style_hint: str,
        user_prefs: dict[str, Any],
        images: list[Image.Image] | None = None,
        scene_notes: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        images = images or []
        img_hashes = [hashlib.md5(img.tobytes()).hexdigest()[:12] for img in images]
        model_tag = f"{self.provider}:{self.openrouter_model if self.provider == 'openrouter' else self.gemini_model}"
        cache_key = self._cache_key(prompt_text, img_hashes, model_tag)

        cached = self._read_cache(cache_key)
        if cached is not None:
            return {**cached, "cached": True}

        t0 = time.time()
        try:
            if self.requests_used_session >= self.max_requests_per_session:
                raise RuntimeError(f"Session request budget reached ({self.max_requests_per_session}).")

            if self.provider == "openrouter":
                raw = self._call_openrouter(prompt_text, images)
                used_model = self.openrouter_model
            elif self.provider == "gemini":
                raw = self._call_gemini_free(prompt_text, images)
                used_model = self.gemini_model
            elif self.provider == "fallback":
                raise RuntimeError("Explicit deterministic fallback mode selected.")
            else:
                raise ValueError(f"Unknown provider: {self.provider}")

            self.requests_used_session += 1
            parsed = _extract_json_block(raw)
            validated = DesignReasoningOutput(**parsed)
            result = {
                "status": "success",
                "provider": self.provider,
                "model": used_model,
                "latency_s": round(time.time() - t0, 2),
                "cached": False,
                "output": validated.model_dump(),
            }
            self._write_cache(cache_key, result)
            return result
        except ValueError:
            raise
        except Exception as exc:
            logger.warning("Free LLM provider '%s' unavailable (%s); using deterministic fallback.", self.provider, exc)
            fb = build_deterministic_fallback(style=style_hint, user_prefs=user_prefs, scene_notes=scene_notes)
            return {
                "status": "fallback_used",
                "provider": "deterministic_fallback",
                "model": "local_template",
                "error": str(exc),
                "latency_s": round(time.time() - t0, 2),
                "cached": False,
                "output": fb.model_dump(),
            }
