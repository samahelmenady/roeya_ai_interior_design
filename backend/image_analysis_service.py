"""
image_analysis_service.py
─────────────────────────
Analyses user-uploaded images with the Gemini Vision model and returns
plain-text enrichment signals that are injected into the design prompt.

No heavy dependencies are added (torch/transformers are NOT used).
Everything runs through the same google-genai SDK already in requirements.txt.

Supported inputs (both optional):
  - spacePhoto   : photo of the room to redesign
  - styleReference: reference image showing the visual style the user wants

The service returns a dict that is merged into user_data before the text
prompt is built.  Raw base64 strings are NEVER forwarded to the text model.
"""

import base64
import logging
import os
import re

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.types import HttpOptions

logger = logging.getLogger(__name__)

VISION_MODEL = "gemini-2.5-flash"
_MAX_IMAGE_BYTES = 10 * 1024 * 1024  # 10 MB guard (frontend already enforces this)

ALLOWED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
    "image/gif",
    "image/heic",
    "image/heif",
}


# ─── helpers ────────────────────────────────────────────────────────────────

def _load_client():
    # Order: root .env (defaults, override=False) → backend .env (overrides, override=True).
    # Matches the corrected order used in app.py and gemini_service.py.
    _root_env    = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
    _backend_env = os.path.join(os.path.dirname(__file__), ".env")
    if os.path.exists(_root_env):
        load_dotenv(_root_env, override=False)
    if os.path.exists(_backend_env):
        load_dotenv(_backend_env, override=True)
    load_dotenv(override=False)
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not configured.")
    return genai.Client(api_key=api_key)


def _decode_data_uri(data_uri: str):
    """
    Split a data URI such as 'data:image/jpeg;base64,/9j/4A...' into
    (bytes, mime_type).  Returns (None, None) on any failure.
    """
    if not data_uri or not data_uri.startswith("data:"):
        return None, None
    try:
        header, encoded = data_uri.split(",", 1)
        mime_match = re.match(r"data:([^;]+);base64", header)
        if not mime_match:
            return None, None
        mime_type = mime_match.group(1).lower()
        if mime_type not in ALLOWED_MIME_TYPES:
            logger.warning("Unsupported image MIME type: %s", mime_type)
            return None, None
        image_bytes = base64.b64decode(encoded)
        if len(image_bytes) > _MAX_IMAGE_BYTES:
            logger.warning("Uploaded image exceeds 10 MB limit; skipping analysis.")
            return None, None
        return image_bytes, mime_type
    except Exception as exc:
        logger.warning("Failed to decode data URI: %s", exc)
        return None, None


def _call_vision(client, image_bytes: bytes, mime_type: str, prompt: str) -> str:
    """
    Send one image + text prompt to Gemini Vision and return the response text.
    Returns an empty string on failure.
    Raw image bytes are NEVER logged.
    """
    try:
        model_name = os.getenv("GEMINI_VISION_MODEL", VISION_MODEL)
        response = client.models.generate_content(
            model=model_name,
            contents=[
                types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
                prompt,
            ],
            config=types.GenerateContentConfig(
                # Vision analysis is fast; cap at 60 s to avoid blocking the pipeline.
                # The google-genai SDK uses HttpOptions for timeout (seconds).
                http_options=types.HttpOptions(timeout=60),
            ),
        )
        return (response.text or "").strip()
    except Exception as exc:
        logger.warning("Gemini Vision call failed: %s", exc)
        return ""


# ─── analysis functions ──────────────────────────────────────────────────────

def _analyze_style_reference(client, image_bytes: bytes, mime_type: str) -> dict:
    """
    Extract design style, palette, mood, and materials from a style reference image.
    Returns a dict with keys: detected_style, style_palette, style_mood, style_materials, style_summary.
    """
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
    raw = _call_vision(client, image_bytes, mime_type, prompt)
    if not raw:
        return {}

    result = {}
    for line in raw.splitlines():
        if line.upper().startswith("STYLE:"):
            result["detected_style"] = line.split(":", 1)[1].strip()
        elif line.upper().startswith("PALETTE:"):
            result["style_palette"] = line.split(":", 1)[1].strip()
        elif line.upper().startswith("MOOD:"):
            result["style_mood"] = line.split(":", 1)[1].strip()
        elif line.upper().startswith("MATERIALS:"):
            result["style_materials"] = line.split(":", 1)[1].strip()
        elif line.upper().startswith("SUMMARY:"):
            result["style_summary"] = line.split(":", 1)[1].strip()

    logger.info("Style reference analysis: %s", result)
    return result


def _analyze_space_photo(client, image_bytes: bytes, mime_type: str) -> dict:
    """
    Extract room type, current condition, and spatial context from a space photo.
    Returns a dict with keys: detected_room_type, space_condition, space_notes.
    """
    prompt = (
        "You are an expert interior design analyst. "
        "Look at this photo of an interior space and answer briefly (plain text, no markdown):\n"
        "1. What type of room or space is this? (e.g. living room, open-plan office, restaurant dining area)\n"
        "2. What is the current condition? (e.g. empty shell, furnished but outdated, under renovation)\n"
        "3. Any notable spatial features? (e.g. large windows, exposed beams, low ceiling, open layout)\n\n"
        "Format your answer as:\n"
        "ROOM_TYPE: <room type>\n"
        "CONDITION: <condition>\n"
        "NOTES: <brief spatial observations, one or two sentences>"
    )
    raw = _call_vision(client, image_bytes, mime_type, prompt)
    if not raw:
        return {}

    result = {}
    for line in raw.splitlines():
        if line.upper().startswith("ROOM_TYPE:"):
            result["detected_room_type"] = line.split(":", 1)[1].strip()
        elif line.upper().startswith("CONDITION:"):
            result["space_condition"] = line.split(":", 1)[1].strip()
        elif line.upper().startswith("NOTES:"):
            result["space_notes"] = line.split(":", 1)[1].strip()

    logger.info("Space photo analysis: %s", result)
    return result


# ─── public API ─────────────────────────────────────────────────────────────

def analyze_uploaded_images(user_data: dict) -> dict:
    """
    Main entry point.  Reads user_data["uploads"] (if present), analyses
    each uploaded image with Gemini Vision, and returns an enrichment dict
    to be merged into user_data before the text prompt is built.

    Supported inputs (both optional):
      - spacePhoto / space_photo   : photo of the room to redesign
      - styleReference / style_reference : reference image for visual style

    Brand logo (brandLogo / brand_logo) is NOT analysed here — it is passed
    directly to Cloudflare as a visual reference for the image model, not
    as a text signal for the concept prompt.  Logo images in uploads are
    preserved in user_data["uploads"] and reach cloudflare_service unchanged.

    When this function returns {}, uploaded images are still present in
    user_data["uploads"] and will be passed to Cloudflare for generation.
    Analysis failure does NOT discard the uploads.

    Raw base64 data is consumed here and must be stripped from user_data
    before passing to the text model (done in gemini_service._strip_uploads_for_prompt).
    """
    uploads = user_data.get("uploads")
    if not isinstance(uploads, dict):
        return {}

    space_photo_uri = uploads.get("spacePhoto") or uploads.get("space_photo")
    style_ref_uri = uploads.get("styleReference") or uploads.get("style_reference")

    if not space_photo_uri and not style_ref_uri:
        return {}

    try:
        client = _load_client()
    except RuntimeError as exc:
        logger.warning(
            "Image analysis skipped — GEMINI_API_KEY not set (%s).  "
            "Uploaded images are still forwarded to Cloudflare for generation.",
            exc,
        )
        return {}

    enrichment = {}

    # Analyse style reference first (highest signal for style selection)
    if style_ref_uri:
        img_bytes, mime_type = _decode_data_uri(style_ref_uri)
        if img_bytes:
            style_data = _analyze_style_reference(client, img_bytes, mime_type)
            enrichment.update(style_data)
        else:
            logger.warning(
                "Style reference image could not be decoded (unsupported format, "
                "too large, or corrupt data URI).  "
                "The image is still forwarded to Cloudflare as a visual reference."
            )

    # Analyse space photo for room context
    if space_photo_uri:
        img_bytes, mime_type = _decode_data_uri(space_photo_uri)
        if img_bytes:
            space_data = _analyze_space_photo(client, img_bytes, mime_type)
            enrichment.update(space_data)
        else:
            logger.warning(
                "Space photo could not be decoded (unsupported format, "
                "too large, or corrupt data URI).  "
                "The image is still forwarded to Cloudflare as a visual reference."
            )

    return enrichment
