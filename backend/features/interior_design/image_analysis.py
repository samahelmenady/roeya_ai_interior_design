"""Analyses user-uploaded images with Gemini Vision to enrich the design prompt."""

from __future__ import annotations

import logging

from backend.providers.gemini_provider import call_vision_model, create_gemini_client
from backend.utils.image_utils import ANALYSIS_ALLOWED_MIME_TYPES, decode_data_uri

logger = logging.getLogger(__name__)


def _analyze_style_reference(client, image_bytes: bytes, mime_type: str) -> dict:
    prompt = (
        "You are an expert interior design analyst. "
        "Look at this style reference image and answer briefly (plain text, no markdown, no lists):\n"
        "1. What interior design style does this image represent? (e.g. Modern, Scandinavian, Industrial)\n"
        "2. What are the 3-5 dominant colors? (use descriptive color names)\n"
        "3. What is the overall mood or atmosphere? (e.g. warm and cosy, cool and minimalist)\n"
        "4. What key materials or textures are visible? (e.g. natural wood, polished concrete, linen)\n\n"
        "Format your answer as:\n"
        "STYLE: <style>\n"
        "PALETTE: <color1>, <color2>, ...\n"
        "MOOD: <mood>\n"
        "MATERIALS: <material1>, <material2>, ...\n"
        "SUMMARY: <one sentence describing the overall design language>"
    )
    raw = call_vision_model(client, image_bytes, mime_type, prompt)
    if not raw:
        return {}

    result = {}
    for line in raw.splitlines():
        upper = line.upper()
        if upper.startswith("STYLE:"):
            result["detected_style"] = line.split(":", 1)[1].strip()
        elif upper.startswith("PALETTE:"):
            result["style_palette"] = line.split(":", 1)[1].strip()
        elif upper.startswith("MOOD:"):
            result["style_mood"] = line.split(":", 1)[1].strip()
        elif upper.startswith("MATERIALS:"):
            result["style_materials"] = line.split(":", 1)[1].strip()
        elif upper.startswith("SUMMARY:"):
            result["style_summary"] = line.split(":", 1)[1].strip()

    logger.info("Style reference analysis: %s", result)
    return result


def _analyze_space_photo(client, image_bytes: bytes, mime_type: str) -> dict:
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
    raw = call_vision_model(client, image_bytes, mime_type, prompt)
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
    Analyse uploaded spacePhoto and styleReference via Gemini Vision.
    Returns plain-text enrichment dict; raw base64 uploads remain untouched in user_data['uploads'].
    """
    uploads = user_data.get("uploads")
    if not isinstance(uploads, dict):
        return {}

    space_photo_uri = uploads.get("spacePhoto") or uploads.get("space_photo")
    style_ref_uri = uploads.get("styleReference") or uploads.get("style_reference")

    if not space_photo_uri and not style_ref_uri:
        return {}

    try:
        client = create_gemini_client()
    except RuntimeError as exc:
        logger.warning(
            "Image analysis skipped — GEMINI_API_KEY not set (%s).  "
            "Uploaded images are still forwarded to Cloudflare for generation.",
            exc,
        )
        return {}

    enrichment = {}

    if style_ref_uri:
        img_bytes, mime_type = decode_data_uri(
            style_ref_uri,
            allowed_mimes=ANALYSIS_ALLOWED_MIME_TYPES,
            label="style_reference",
        )
        if img_bytes and mime_type:
            enrichment.update(_analyze_style_reference(client, img_bytes, mime_type))
        else:
            logger.warning(
                "Style reference image could not be decoded.  "
                "The image is still forwarded to Cloudflare as a visual reference."
            )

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
