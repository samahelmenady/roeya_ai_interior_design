"""Analyses user-uploaded images with Gemini Vision to enrich the design prompt."""

from __future__ import annotations

import io
import logging

from PIL import Image

from backend.providers.gemini_provider import call_vision_model, create_gemini_client
from backend.utils.image_utils import ANALYSIS_ALLOWED_MIME_TYPES, decode_data_uri

logger = logging.getLogger(__name__)


def _compress_for_vision(image_bytes: bytes, mime_type: str, max_dim: int = 1024, quality: int = 82) -> tuple[bytes, str]:
    """Return a JPEG-compressed copy (max 1024px) for Gemini Vision without altering originals."""
    try:
        with Image.open(io.BytesIO(image_bytes)) as img:
            img = img.convert("RGB")
            img.thumbnail((max_dim, max_dim))
            buf = io.BytesIO()
            img.save(buf, format="JPEG", quality=quality, optimize=True)
            return buf.getvalue(), "image/jpeg"
    except Exception as exc:
        logger.warning("Vision image compression skipped (%s) — using original bytes.", exc)
        return image_bytes, mime_type


def _analyze_space_photo(client, image_bytes: bytes, mime_type: str) -> dict:
    vision_bytes, vision_mime = _compress_for_vision(image_bytes, mime_type)
    prompt = (
        "You are an expert interior design analyst. "
        "Look at this photo of an interior space and answer briefly (plain text, no markdown):\n"
        "1. What type of room or space is this? (e.g. living room, bedroom, open-plan office, restaurant dining area)\n"
        "2. What is the current condition? (e.g. empty shell, furnished but outdated, under renovation)\n"
        "3. Key architectural and spatial features to preserve: exact positions of doors and windows, ceiling height/beams, wall proportions, existing furniture/materials, and natural light direction.\n\n"
        "Format your answer as:\n"
        "ROOM_TYPE: <room type>\n"
        "CONDITION: <condition>\n"
        "NOTES: <concise architectural observations including doors, windows, ceiling, and layout>"
    )
    raw = call_vision_model(client, vision_bytes, vision_mime, prompt)
    if not raw:
        return {}

    result = {}
    for line in raw.splitlines():
        upper = line.upper()
        if upper.startswith("ROOM_TYPE:"):
            result["detected_room_type"] = line.split(":", 1)[1].strip()
        elif upper.startswith("CONDITION:"):
            result["space_condition"] = line.split(":", 1)[1].strip()
        elif upper.startswith("NOTES:"):
            result["space_notes"] = line.split(":", 1)[1].strip()

    logger.info("Space photo analysis: %s", result)
    return result


def analyze_uploaded_images(user_data: dict) -> dict:
    """
    Analyse uploaded spacePhoto via Gemini Vision.
    Returns plain-text enrichment dict; raw base64 uploads remain untouched in user_data['uploads'].
    """
    uploads = user_data.get("uploads")
    if not isinstance(uploads, dict):
        return {}

    space_photo_uri = uploads.get("spacePhoto") or uploads.get("space_photo")

    if not space_photo_uri:
        return {}

    try:
        client = create_gemini_client()
    except RuntimeError as exc:
        logger.warning(
            "Image analysis skipped — GEMINI_API_KEY not set (%s). "
            "Uploaded images are still forwarded to OpenRouter for generation.",
            exc,
        )
        return {}

    enrichment = {}

    if space_photo_uri:
        img_bytes, mime_type = decode_data_uri(
            space_photo_uri,
            allowed_mimes=ANALYSIS_ALLOWED_MIME_TYPES,
            label="space_photo",
        )
        if img_bytes and mime_type:
            enrichment.update(_analyze_space_photo(client, img_bytes, mime_type))
        else:
            logger.warning(
                "Space photo could not be decoded.  "
                "The image is still forwarded to Cloudflare as a visual reference."
            )

    return enrichment
