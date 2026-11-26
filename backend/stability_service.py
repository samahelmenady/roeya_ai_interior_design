"""
stability_service.py
────────────────────
Calls Stability AI's REST API to generate interior design images using
uploaded reference images.

Verified endpoint documentation (stability.ai/docs, Nov 2026):
  • POST /v2beta/stable-image/control/style
      Generates a new image whose style is extracted from a control image.
      Accepts: image (style ref), prompt, negative_prompt, aspect_ratio,
               fidelity (0-1), seed, output_format
      Cost: 5 credits ($0.05) per call.

  • POST /v2beta/stable-image/control/style-transfer
      Maps the artistic style of a style_image onto an init_image while
      preserving the init_image's composition structure.
      Accepts: init_image (space photo), style_image (style ref), prompt,
               negative_prompt, style_strength (0-1), seed, output_format
      Cost: 8 credits ($0.08) per call.
      NOTE: "composition preserved" here means the broad layout of the
      init_image; exact architectural fidelity is NOT guaranteed.

Both endpoints accept multipart/form-data and return
  Accept: application/json  →  { "image": "<base64>", "finish_reason": "...", "seed": int }

No new pip dependencies are needed beyond `requests` (already in requirements.txt).
API key is read from STABILITY_API_KEY environment variable.
"""

import base64
import logging
import os
import re

import requests
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

STABILITY_BASE_URL = "https://api.stability.ai/v2beta/stable-image/control"
_STYLE_ENDPOINT = f"{STABILITY_BASE_URL}/style"
_STYLE_TRANSFER_ENDPOINT = f"{STABILITY_BASE_URL}/style-transfer"

_MAX_IMAGE_BYTES = 10 * 1024 * 1024   # 10 MB hard limit
_DEFAULT_ASPECT = "1:1"
_DEFAULT_OUTPUT_FMT = "jpeg"
STABILITY_TIMEOUT = 120               # seconds


def _load_api_key() -> str | None:
    load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
    load_dotenv(os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env"))
    load_dotenv()
    return os.getenv("STABILITY_API_KEY") or None


def _decode_data_uri(data_uri: str):
    """
    Decode a base64 data URI into (bytes, mime_type).
    Returns (None, None) on any failure.
    """
    if not data_uri or not data_uri.startswith("data:"):
        return None, None
    try:
        header, encoded = data_uri.split(",", 1)
        mime_match = re.match(r"data:([^;]+);base64", header)
        if not mime_match:
            return None, None
        mime_type = mime_match.group(1).lower()
        image_bytes = base64.b64decode(encoded)
        if len(image_bytes) > _MAX_IMAGE_BYTES:
            logger.warning("Image exceeds 10 MB; skipping Stability generation.")
            return None, None
        return image_bytes, mime_type
    except Exception as exc:
        logger.warning("Failed to decode data URI for Stability: %s", exc)
        return None, None


def _headers(api_key: str) -> dict:
    return {
        "authorization": f"Bearer {api_key}",
        "accept": "application/json",
    }


def _parse_stability_response(response: requests.Response) -> dict:
    """
    Parse the JSON response from Stability AI.
    Returns dict with keys: image_base64, mime_type, seed, finish_reason.
    Raises ValueError on unexpected response.
    """
    response.raise_for_status()
    data = response.json()

    finish = data.get("finish_reason", "")
    if finish not in ("SUCCESS", ""):
        raise ValueError(f"Stability returned finish_reason={finish!r}. Response: {data}")

    image_b64 = data.get("image")
    if not image_b64:
        raise ValueError(f"No 'image' field in Stability response: {data}")

    return {
        "image_base64": image_b64,
        "mime_type": f"image/{_DEFAULT_OUTPUT_FMT}",
        "seed": data.get("seed"),
        "finish_reason": finish,
    }


# ─── public entry points ─────────────────────────────────────────────────────

def generate_with_style_reference(
    prompt: str,
    style_ref_uri: str,
    negative_prompt: str = "",
    fidelity: float = 0.5,
    seed: int = 0,
) -> dict:
    """
    Generate a new image guided by a style reference image.

    Uses: POST /v2beta/stable-image/control/style
    The style reference is used to extract the visual language (colours,
    texture, materials, mood).  The content of the new image is determined
    by `prompt`.  No layout from the reference is preserved.

    Returns a result dict on success, raises on failure.
    """
    api_key = _load_api_key()
    if not api_key:
        raise RuntimeError("STABILITY_API_KEY is not set.")

    img_bytes, mime_type = _decode_data_uri(style_ref_uri)
    if img_bytes is None:
        raise ValueError("Style reference image could not be decoded.")

    files = {"image": (f"style_ref.{mime_type.split('/')[-1]}", img_bytes, mime_type)}
    data = {
        "prompt": prompt[:10000],
        "output_format": _DEFAULT_OUTPUT_FMT,
        "fidelity": str(max(0.0, min(1.0, fidelity))),
        "seed": str(seed),
    }
    if negative_prompt:
        data["negative_prompt"] = negative_prompt[:10000]

    logger.info("Calling Stability /control/style (style-reference-only mode).")
    response = requests.post(
        _STYLE_ENDPOINT,
        headers=_headers(api_key),
        files=files,
        data=data,
        timeout=STABILITY_TIMEOUT,
    )
    result = _parse_stability_response(response)
    result["provider"] = "stability_style"
    result["endpoint"] = "control/style"
    return result


def generate_with_style_transfer(
    prompt: str,
    space_photo_uri: str,
    style_ref_uri: str,
    negative_prompt: str = "",
    style_strength: float = 0.7,
    seed: int = 0,
) -> dict:
    """
    Apply the visual style of `style_ref_uri` onto the composition of
    `space_photo_uri`.

    Uses: POST /v2beta/stable-image/control/style-transfer
    The init_image (space photo) broadly guides the layout/composition;
    the style_image drives colour, texture, and mood.

    IMPORTANT: This endpoint preserves the broad composition of the space
    photo but does NOT guarantee exact architectural or furniture fidelity.
    Layout and proportions may change.

    Returns a result dict on success, raises on failure.
    """
    api_key = _load_api_key()
    if not api_key:
        raise RuntimeError("STABILITY_API_KEY is not set.")

    space_bytes, space_mime = _decode_data_uri(space_photo_uri)
    style_bytes, style_mime = _decode_data_uri(style_ref_uri)

    if space_bytes is None:
        raise ValueError("Space photo image could not be decoded.")
    if style_bytes is None:
        raise ValueError("Style reference image could not be decoded.")

    files = {
        "init_image": (f"space.{space_mime.split('/')[-1]}", space_bytes, space_mime),
        "style_image": (f"style_ref.{style_mime.split('/')[-1]}", style_bytes, style_mime),
    }
    data = {
        "output_format": _DEFAULT_OUTPUT_FMT,
        "style_strength": str(max(0.0, min(1.0, style_strength))),
        "seed": str(seed),
    }
    if prompt:
        data["prompt"] = prompt[:10000]
    if negative_prompt:
        data["negative_prompt"] = negative_prompt[:10000]

    logger.info("Calling Stability /control/style-transfer (space photo + style ref).")
    response = requests.post(
        _STYLE_TRANSFER_ENDPOINT,
        headers=_headers(api_key),
        files=files,
        data=data,
        timeout=STABILITY_TIMEOUT,
    )
    result = _parse_stability_response(response)
    result["provider"] = "stability_style_transfer"
    result["endpoint"] = "control/style-transfer"
    return result


def generate_image_with_uploads(
    prompt: str,
    negative_prompt: str,
    uploads: dict,
    style_strength: float = 0.7,
    fidelity: float = 0.5,
) -> dict:
    """
    High-level dispatcher:
      - Both space photo + style ref  → style-transfer endpoint
      - Style ref only               → style-guide endpoint
      - Space photo only             → style-guide endpoint (style from prompt)
      - No uploads                   → raises RuntimeError (caller uses fallback)

    Returns dict with: image_base64, mime_type, provider, endpoint, seed
    """
    style_ref_uri = uploads.get("styleReference") or uploads.get("style_reference") or ""
    space_photo_uri = uploads.get("spacePhoto") or uploads.get("space_photo") or ""

    has_style = bool(style_ref_uri and style_ref_uri.startswith("data:"))
    has_space = bool(space_photo_uri and space_photo_uri.startswith("data:"))

    if not has_style and not has_space:
        raise RuntimeError("No usable uploads — Stability generation skipped.")

    if has_style and has_space:
        logger.info("Using Stability style-transfer (space photo + style ref).")
        return generate_with_style_transfer(
            prompt=prompt,
            space_photo_uri=space_photo_uri,
            style_ref_uri=style_ref_uri,
            negative_prompt=negative_prompt,
            style_strength=style_strength,
        )
    elif has_style:
        logger.info("Using Stability style-guide (style ref only).")
        return generate_with_style_reference(
            prompt=prompt,
            style_ref_uri=style_ref_uri,
            negative_prompt=negative_prompt,
            fidelity=fidelity,
        )
    else:
        # Space photo only, no style ref → use style guide with space photo
        # as the control image; the prompt carries the style intent.
        logger.info("Using Stability style-guide (space photo as control image, style from prompt).")
        return generate_with_style_reference(
            prompt=prompt,
            style_ref_uri=space_photo_uri,
            negative_prompt=negative_prompt,
            fidelity=fidelity,
        )
