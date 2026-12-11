"""Google Gemini AI provider wrapper (text JSON generation & vision analysis)."""

from __future__ import annotations

import logging
from google import genai
from google.genai import types

from backend.core.config import (
    get_gemini_api_key,
    get_gemini_text_model,
    get_gemini_vision_model,
)

logger = logging.getLogger(__name__)


def create_gemini_client(timeout_ms: int | None = None) -> genai.Client:
    """Create a configured google-genai Client using GEMINI_API_KEY."""
    api_key = get_gemini_api_key()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured.")
    if timeout_ms is not None:
        return genai.Client(api_key=api_key, http_options=types.HttpOptions(timeout=timeout_ms))
    return genai.Client(api_key=api_key)


def generate_json_content(client: genai.Client, prompt: str, temperature: float = 0.7):
    """Call Gemini text model requesting JSON output."""
    model_name = get_gemini_text_model()
    logger.info("Using Gemini text model: %s", model_name)
    return client.models.generate_content(
        model=model_name,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature,
            response_mime_type="application/json",
        ),
    )


def call_vision_model(
    client: genai.Client,
    image_bytes: bytes,
    mime_type: str,
    prompt: str,
    timeout_sec: int = 30,
) -> str:
    """Send one image + prompt to Gemini Vision and return response text (or '')."""
    try:
        model_name = get_gemini_vision_model()
        response = client.models.generate_content(
            model=model_name,
            contents=[
                types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
                prompt,
            ],
            config=types.GenerateContentConfig(
                http_options=types.HttpOptions(timeout=timeout_sec * 1000),
            ),
        )
        return (response.text or "").strip()
    except Exception as exc:
        logger.warning("Gemini Vision call failed: %s", exc)
        return ""
