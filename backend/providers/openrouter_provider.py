"""OpenRouter Image Generation provider (bytedance-seed/seedream-5-0-flash)."""

from __future__ import annotations

import base64
import logging
import os
import re
import time

import requests

from backend.core.config import (
    FRONTEND_DIR,
    get_openrouter_api_key,
    get_openrouter_image_config,
    get_openrouter_image_model,
)
from backend.features.interior_design.prompt_builder import build_structured_image_prompt

logger = logging.getLogger(__name__)

OPENROUTER_IMAGES_URL = "https://openrouter.ai/api/v1/images"
_DATA_URI_RE = re.compile(r"^data:([^;]+);base64,(.+)$", re.DOTALL)


class OpenRouterError(Exception):
    """Base error for OpenRouter image generation."""

    error_type = "OPENROUTER_ERROR"


class OpenRouterNotConfiguredError(OpenRouterError):
    error_type = "OPENROUTER_NOT_CONFIGURED"


class OpenRouterAuthError(OpenRouterError):
    error_type = "OPENROUTER_AUTH_ERROR"


class OpenRouterQuotaError(OpenRouterError):
    error_type = "OPENROUTER_QUOTA_ERROR"


class OpenRouterRateLimitError(OpenRouterError):
    error_type = "OPENROUTER_RATE_LIMIT"


class OpenRouterTimeoutError(OpenRouterError):
    error_type = "OPENROUTER_TIMEOUT"


class OpenRouterDownloadTimeoutError(OpenRouterError):
    error_type = "OPENROUTER_DOWNLOAD_TIMEOUT"


class OpenRouterInvalidRequestError(OpenRouterError):
    error_type = "OPENROUTER_INVALID_REQUEST"


class OpenRouterInvalidResponseError(OpenRouterError):
    error_type = "OPENROUTER_INVALID_RESPONSE"


class OpenRouterTransientError(OpenRouterError):
    error_type = "OPENROUTER_TRANSIENT"


def is_configured() -> bool:
    """Return True if OPENROUTER_API_KEY is present and non-placeholder."""
    return bool(get_openrouter_api_key())


def _extract_data_uri(value: str | None) -> tuple[str, str] | None:
    if not value or not isinstance(value, str):
        return None
    val = value.strip()
    m = _DATA_URI_RE.match(val)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    if len(val) > 64 and not val.startswith("http"):
        return "image/jpeg", val
    return None


def _build_image_prompt(concept: dict, user_data: dict, has_space: bool, has_logo: bool) -> str:
    """Build a structured architectural image prompt from all user UI selections and concept."""
    return build_structured_image_prompt(concept, user_data, max_chars=2000)


def _load_palette_reference_uri(user_data: dict) -> str | None:
    meta = user_data.get("color_palette_meta")
    if not isinstance(meta, dict):
        return None
    rel_img = str(meta.get("image") or "").strip().lstrip("/")
    if not rel_img:
        return None
    palette_root = os.path.realpath(os.path.join(FRONTEND_DIR, "assets", "Color Palette"))
    candidate = os.path.realpath(os.path.join(FRONTEND_DIR, rel_img))
    if not candidate.startswith(palette_root + os.sep) or not os.path.isfile(candidate):
        return None
    try:
        with open(candidate, "rb") as fh:
            b64 = base64.b64encode(fh.read()).decode("utf-8")
        return f"data:image/png;base64,{b64}"
    except OSError:
        return None


def _build_input_references(user_data: dict) -> tuple[list[dict], bool, bool]:
    uploads = user_data.get("uploads") if isinstance(user_data.get("uploads"), dict) else {}
    refs: list[dict] = []
    has_space = False
    has_logo = False

    space_raw = uploads.get("spacePhoto") or uploads.get("space_photo")
    space_parsed = _extract_data_uri(space_raw)
    if space_parsed:
        mime, b64 = space_parsed
        refs.append({"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}})
        has_space = True

    logo_raw = uploads.get("brandLogo") or uploads.get("brand_logo")
    logo_parsed = _extract_data_uri(logo_raw)
    if logo_parsed:
        mime, b64 = logo_parsed
        refs.append({"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}})
        has_logo = True

    palette_uri = _load_palette_reference_uri(user_data)
    if palette_uri:
        refs.append({"type": "image_url", "image_url": {"url": palette_uri}})

    return refs, has_space, has_logo


def _fetch_image_as_base64(url: str, timeout_sec: int) -> tuple[str, str]:
    t_dl = time.time()
    try:
        resp = requests.get(url, timeout=timeout_sec)
    except requests.Timeout as exc:
        logger.warning("OpenRouter image download timed out after %.1fs (limit=%ss).", time.time() - t_dl, timeout_sec)
        raise OpenRouterDownloadTimeoutError(
            f"Generated image download timed out after {timeout_sec}s."
        ) from exc
    except requests.RequestException as exc:
        raise OpenRouterTransientError(f"OpenRouter image download failed: {exc}") from exc

    if resp.status_code != 200 or not resp.content:
        raise OpenRouterInvalidResponseError(f"Failed to download generated image (HTTP {resp.status_code}).")
    mime = (resp.headers.get("Content-Type") or "image/png").split(";")[0].strip()
    if not mime.startswith("image/"):
        mime = "image/png"
    b64 = base64.b64encode(resp.content).decode("utf-8")
    logger.info("OpenRouter image download complete (%.1fs, bytes=%d).", time.time() - t_dl, len(resp.content))
    return b64, mime


def generate_image(concept: dict, user_data: dict) -> dict:
    """Generate a single decor image via OpenRouter POST /api/v1/images."""
    api_key = get_openrouter_api_key()
    if not api_key:
        raise OpenRouterNotConfiguredError(
            "OpenRouter image generation is not configured. Set OPENROUTER_API_KEY in .env."
        )

    model = get_openrouter_image_model()
    cfg = get_openrouter_image_config()
    refs, has_space, has_logo = _build_input_references(user_data)
    prompt = _build_image_prompt(concept, user_data, has_space, has_logo)

    payload: dict = {
        "model": model,
        "prompt": prompt,
        "n": 1,
        "resolution": cfg["resolution"],
        "aspect_ratio": cfg["aspect_ratio"],
        "output_format": cfg["output_format"],
    }
    if refs:
        payload["input_references"] = refs

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    t_gen = time.time()
    try:
        resp = requests.post(
            OPENROUTER_IMAGES_URL,
            json=payload,
            headers=headers,
            timeout=cfg["timeout_sec"],
        )
    except requests.Timeout as exc:
        logger.warning(
            "OpenRouter generation request timed out after %.1fs (limit=%ss, model=%s, refs=%d).",
            time.time() - t_gen,
            cfg["timeout_sec"],
            model,
            len(refs),
        )
        raise OpenRouterTimeoutError(
            f"OpenRouter image generation timed out after {cfg['timeout_sec']}s."
        ) from exc
    except requests.RequestException as exc:
        raise OpenRouterTransientError(f"OpenRouter network error: {exc}") from exc

    gen_sec = time.time() - t_gen
    header_req_id = resp.headers.get("x-request-id") or resp.headers.get("openrouter-request-id")

    if resp.status_code in (401, 403):
        raise OpenRouterAuthError("OpenRouter authentication failed. Check OPENROUTER_API_KEY.")
    if resp.status_code == 402:
        raise OpenRouterQuotaError("OpenRouter credits exhausted (HTTP 402). Please top up your balance.")
    if resp.status_code == 429:
        raise OpenRouterRateLimitError("OpenRouter rate limit exceeded (HTTP 429). Please wait and try again.")
    if resp.status_code in (400, 422):
        raise OpenRouterInvalidRequestError(f"OpenRouter rejected the image request (HTTP {resp.status_code}).")
    if resp.status_code >= 500:
        raise OpenRouterTransientError(f"OpenRouter server error (HTTP {resp.status_code}).")
    if resp.status_code != 200:
        raise OpenRouterInvalidResponseError(f"Unexpected OpenRouter status (HTTP {resp.status_code}).")

    try:
        body = resp.json()
    except ValueError as exc:
        raise OpenRouterInvalidResponseError("OpenRouter returned invalid JSON.") from exc

    body_req_id = body.get("id") if isinstance(body, dict) else None
    request_id = body_req_id or header_req_id or "n/a"
    usage = body.get("usage") if isinstance(body, dict) else None
    cost = usage.get("cost") if isinstance(usage, dict) else None
    logger.info(
        "OpenRouter generation response complete (%.1fs, model=%s, request_id=%s, cost=%s).",
        gen_sec,
        model,
        request_id,
        cost if cost is not None else "n/a",
    )

    data = body.get("data") if isinstance(body, dict) else None
    if not isinstance(data, list) or not data:
        raise OpenRouterInvalidResponseError("OpenRouter response missing image data.")

    first = data[0] if isinstance(data[0], dict) else {}
    b64_json = first.get("b64_json")
    image_url = first.get("url")
    expected_mime = f"image/{'jpeg' if cfg['output_format'] == 'jpeg' else 'png'}"

    if b64_json and isinstance(b64_json, str):
        return {
            "image_generation_status": "success",
            "image_provider": "openrouter",
            "image_model": model,
            "image_request_id": request_id,
            "image_base64": b64_json.strip(),
            "image_mime_type": expected_mime,
            "image_url": image_url,
            "image_url_prompt": prompt,
        }

    if image_url and isinstance(image_url, str):
        fetched_b64, fetched_mime = _fetch_image_as_base64(image_url, cfg["download_timeout_sec"])
        return {
            "image_generation_status": "success",
            "image_provider": "openrouter",
            "image_model": model,
            "image_request_id": request_id,
            "image_base64": fetched_b64,
            "image_mime_type": fetched_mime,
            "image_url": image_url,
            "image_url_prompt": prompt,
        }

    raise OpenRouterInvalidResponseError("OpenRouter response contained neither b64_json nor url.")
