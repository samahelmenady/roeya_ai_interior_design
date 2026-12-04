"""Cloudflare Workers AI image generation provider."""

from __future__ import annotations

import logging
import time
import requests

from backend.core.config import get_cloudflare_raw_config, is_placeholder
from backend.core.exceptions import (
    CfAuthError,
    CfInvalidRequestError,
    CfInvalidResponseError,
    CfQuotaError,
    CfTransientError,
    CfUnsupportedImageError,
    CloudflareError,
)
from backend.features.interior_design.prompt_builder import (
    ARABIC_DESIGN_TRANSLATIONS,
    build_structured_image_prompt,
    validate_prompt,
)
from backend.utils.image_utils import (
    CLOUDFLARE_SUPPORTED_MIME_TYPES,
    decode_data_uri,
    detect_image_mime,
    ext_for_mime,
)

logger = logging.getLogger(__name__)

_CF_API_BASE = "https://api.cloudflare.com/client/v4/accounts"
_DEFAULT_WIDTH = 1024
_DEFAULT_HEIGHT = 1024
_CONNECT_TIMEOUT = 15
_READ_TIMEOUT = 90
_RETRY_DELAYS = (0, 3, 8)


def _load_config() -> tuple[str, str, str]:
    account_id, api_token, model = get_cloudflare_raw_config()
    if is_placeholder(account_id):
        raise CfAuthError(
            "CLOUDFLARE_ACCOUNT_ID is not set (or still holds the placeholder value).  "
            "Add your real Account ID to backend/.env — see .env.example for instructions."
        )
    if is_placeholder(api_token):
        raise CfAuthError(
            "CLOUDFLARE_API_TOKEN is not set (or still holds the placeholder value).  "
            "Add your real API token to backend/.env — see .env.example for instructions."
        )
    return account_id, api_token, model


def _build_endpoint(account_id: str, model: str) -> str:
    return f"{_CF_API_BASE}/{account_id}/ai/run/{model}"


def _decode_data_uri(data_uri: str, label: str = "image") -> tuple[bytes | None, str | None]:
    return decode_data_uri(
        data_uri,
        allowed_mimes=CLOUDFLARE_SUPPORTED_MIME_TYPES,
        check_magic=True,
        reject_heic_for_cf=True,
        label=label,
    )


def _parse_cf_response(response: requests.Response) -> str:
    status = response.status_code

    if status in (401, 403):
        try:
            body = response.json()
        except Exception:
            body = {}
        errors = body.get("errors") or []
        code_str = ""
        detail = response.text[:200]
        if errors and isinstance(errors, list) and isinstance(errors[0], dict):
            err_code = errors[0].get("code")
            err_msg = errors[0].get("message")
            code_str = f", code {err_code}" if err_code is not None else ""
            detail = err_msg if err_msg else detail
        raise CfAuthError(
            f"Cloudflare authentication failed (HTTP {status}{code_str}): {detail}.  "
            "Ensure CLOUDFLARE_API_TOKEN has Account > 'Workers AI: Read' (or 'Workers AI: Write') permission "
            "for the configured account, or create a token via Dashboard > Workers AI > Use REST API."
        )

    if status == 429:
        try:
            body = response.json()
        except Exception:
            body = {}
        errors = body.get("errors") or []
        detail = errors[0].get("message") if errors else "Daily Neurons quota exhausted."
        raise CfQuotaError(
            f"Cloudflare quota exhausted (HTTP 429): {detail}.  "
            "The free tier allows 10,000 Neurons per day, resetting at 00:00 UTC."
        )

    if status == 400:
        try:
            body = response.json()
        except Exception:
            body = {}
        errors = body.get("errors") or []
        detail = errors[0].get("message") if errors else response.text[:300]
        raise CfInvalidRequestError(f"Cloudflare rejected the request (HTTP 400): {detail}.")

    if status >= 500:
        raise CfTransientError(
            f"Cloudflare returned a server error (HTTP {status}).  "
            "This is typically transient — retrying."
        )

    if not response.ok:
        raise CfInvalidResponseError(
            f"Unexpected Cloudflare HTTP status {status}: {response.text[:300]}"
        )

    try:
        body = response.json()
    except Exception as exc:
        raise CfInvalidResponseError(
            f"Cloudflare response is not valid JSON: {exc}.  "
            f"First 200 bytes: {response.content[:200]!r}"
        ) from exc

    if not body.get("success"):
        errors = body.get("errors") or []
        detail = errors[0].get("message") if errors else str(body)
        raise CfInvalidResponseError(f"Cloudflare returned success=false: {detail}")

    result = body.get("result") or {}
    image_b64 = result.get("image")
    if not image_b64:
        raise CfInvalidResponseError(
            f"Cloudflare response missing result.image field.  "
            f"Full result object: {result}"
        )

    return image_b64


def build_cloudflare_prompt(concept: dict, user_data: dict) -> str:
    """Build structured image prompt for Cloudflare Workers AI."""
    return build_structured_image_prompt(
        concept,
        user_data,
        max_chars=2000,
        extra_arabic_dict=ARABIC_DESIGN_TRANSLATIONS,
    )


def generate_image(
    concept: dict,
    user_data: dict,
    width: int = _DEFAULT_WIDTH,
    height: int = _DEFAULT_HEIGHT,
) -> dict:
    """Generate an interior design image via Cloudflare Workers AI."""
    account_id, api_token, model = _load_config()
    endpoint = _build_endpoint(account_id, model)

    width = int(user_data.get("width") or width)
    height = int(user_data.get("height") or height)
    prompt = build_cloudflare_prompt(concept, user_data)
    validate_prompt(prompt, width, height)
    logger.info(
        "Cloudflare Workers AI: preparing request — model=%s width=%d height=%d",
        model, width, height,
    )
    logger.debug("Cloudflare prompt length: %d chars", len(prompt))

    uploads = user_data.get("uploads") if isinstance(user_data.get("uploads"), dict) else {}
    space_photo_uri = uploads.get("spacePhoto") or uploads.get("space_photo") or ""
    style_ref_uri = uploads.get("styleReference") or uploads.get("style_reference") or ""
    logo_uri = uploads.get("brandLogo") or uploads.get("brand_logo") or ""

    try:
        space_bytes, space_mime = _decode_data_uri(space_photo_uri, "space_photo")
        style_bytes, style_mime = _decode_data_uri(style_ref_uri, "style_reference")
        logo_bytes, logo_mime = _decode_data_uri(logo_uri, "brand_logo")
    except CfUnsupportedImageError:
        raise

    has_space = space_bytes is not None
    has_style = style_bytes is not None
    has_logo = logo_bytes is not None

    if has_space and has_style:
        flow = "space_photo + style_reference"
    elif has_space:
        flow = "space_photo_only"
    elif has_style:
        flow = "style_reference_only"
    else:
        flow = "text_only"
    if has_logo:
        flow += " + logo"

    logger.info("Cloudflare generation flow: %s", flow)

    form_data = {
        "prompt": prompt,
        "width": str(width),
        "height": str(height),
    }
    import os
    steps_env = (os.getenv("CLOUDFLARE_IMAGE_STEPS") or "").strip()
    if steps_env.isdigit() and int(steps_env) > 0:
        form_data["steps"] = steps_env

    file_slots: list[tuple[bytes, str]] = []
    if has_space:
        file_slots.append((space_bytes, space_mime))
    if has_style:
        file_slots.append((style_bytes, style_mime))
    if has_logo:
        file_slots.append((logo_bytes, logo_mime))

    # Build multipart/form-data payload explicitly for all requests (including text-only),
    # as required by Cloudflare Workers AI FLUX.2 endpoints.
    multipart_files: list[tuple[str, tuple[str | None, bytes | str] | tuple[str, bytes, str]]] = [
        (k, (None, v)) for k, v in form_data.items()
    ]
    for idx, (img_bytes, mime) in enumerate(file_slots):
        field_name = f"input_image_{idx}"
        filename = f"image_{idx}.{ext_for_mime(mime)}"
        multipart_files.append((field_name, (filename, img_bytes, mime)))
        logger.info("Attached %s as %s (%d bytes, %s).", field_name, filename, len(img_bytes), mime)

    headers = {"Authorization": f"Bearer {api_token}"}

    last_exc: Exception | None = None
    for attempt, delay in enumerate(_RETRY_DELAYS):
        if delay:
            logger.info(
                "Cloudflare transient error — retrying in %ds (attempt %d/%d).",
                delay, attempt + 1, len(_RETRY_DELAYS),
            )
            time.sleep(delay)

        try:
            response = requests.post(
                endpoint,
                headers=headers,
                files=multipart_files,
                timeout=(_CONNECT_TIMEOUT, _READ_TIMEOUT),
            )
            image_b64 = _parse_cf_response(response)
            mime_type = detect_image_mime(image_b64)
            logger.info(
                "Cloudflare image generated successfully — flow=%s model=%s mime=%s.",
                flow, model, mime_type,
            )
            return {
                "image_generation_status": "success",
                "image_provider": "cloudflare_flux2_klein",
                "image_base64": image_b64,
                "image_mime_type": mime_type,
                "image_url": None,
                "image_url_prompt": prompt,
                "cf_model": model,
                "cf_flow": flow,
            }
        except (CfAuthError, CfQuotaError, CfInvalidRequestError):
            raise
        except (CfTransientError, requests.exceptions.RequestException) as exc:
            last_exc = exc
            if attempt == len(_RETRY_DELAYS) - 1:
                break
            logger.warning("Cloudflare transient error (will retry): %s", exc)
            continue
        except CloudflareError:
            raise

    raise CfTransientError(
        f"Cloudflare Workers AI did not respond after {len(_RETRY_DELAYS)} attempts.  "
        f"Last error: {last_exc}"
    )


def is_configured() -> bool:
    """Return True if both CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN are real values."""
    account_id, api_token, _ = get_cloudflare_raw_config()
    return not is_placeholder(account_id) and not is_placeholder(api_token)
