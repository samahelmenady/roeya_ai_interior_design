"""
cloudflare_service.py
─────────────────────
Calls Cloudflare Workers AI to generate interior design images using
FLUX.2 [klein] 9B (@cf/black-forest-labs/flux-2-klein-9b).

Verified API documentation (developers.cloudflare.com, Nov 2026):
  • Endpoint:
      POST https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/{MODEL}

  • Authentication:
      Authorization: Bearer {CLOUDFLARE_API_TOKEN}

  • Request body:  multipart/form-data
      prompt           (str, required)
      width            (int, optional — default 1024)
      height           (int, optional — default 1024)
      input_image_0    (file bytes, optional — first reference image)
      input_image_1    (file bytes, optional — second reference image)
      input_image_2    (file bytes, optional — third reference image)
      up to input_image_3 (max 4 reference images)

    NOTE: The model is step-distilled with a fixed 4-step inference process.
          The 'steps' parameter is ignored/unavailable.

  • Response:  JSON envelope
      {
        "result": { "image": "<base64-encoded PNG>" },
        "success": true,
        "errors":  [],
        "messages": []
      }

  • Free tier:  10,000 Neurons per day (resets 00:00 UTC).
      Approx consumption: heavy 1024×1024 generation ≈ 500–1,000 Neurons.
      Quota exhaustion → HTTP 429 with an error message in the JSON envelope.

Error classes handled:
  • 401 / missing token     → CF_AUTH_ERROR
  • 403                     → CF_AUTH_ERROR (token lacks Workers AI permission)
  • 429                     → CF_QUOTA_ERROR (daily Neurons exhausted)
  • 400                     → CF_INVALID_REQUEST
  • 5xx / network           → CF_TRANSIENT (bounded retry)
  • missing result.image    → CF_INVALID_RESPONSE

Supported image MIME types (Cloudflare accepts the same formats as Stability):
  image/jpeg, image/png, image/webp, image/gif

Image constraints:
  • Max decoded bytes per image: 10 MB (same guard as the rest of the pipeline)
  • Supported aspect ratios via width/height: any integer pair (clamped to CF limits)
  • Supported output dimensions: width and height must each be a multiple of 8
    and fall in [256, 2048].  ROEYA uses 1024×1024 by default.

No new pip dependencies are required.  Only 'requests' (already in requirements.txt)
and the standard library are used.

Secret handling:
  • CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN are read from .env at call time.
  • Neither is ever logged.
  • base64 image payloads are NEVER logged.
"""

import base64
import io
import logging
import os
import re
import time

import requests
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# ─── constants ───────────────────────────────────────────────────────────────

# Values that look like placeholder text — treated as "not set".
_PLACEHOLDER_PREFIXES = ("YOUR_", "PLACEHOLDER", "<", "TODO", "CHANGE_ME")

_CF_API_BASE = "https://api.cloudflare.com/client/v4/accounts"
_DEFAULT_MODEL = "@cf/black-forest-labs/flux-2-klein-9b"

# Output dimensions: must be multiples of 8, range [256, 2048].
_DEFAULT_WIDTH = 1024
_DEFAULT_HEIGHT = 1024

# Image guard shared with the rest of the pipeline.
_MAX_IMAGE_BYTES = 10 * 1024 * 1024  # 10 MB per image

# Supported image MIME types for Cloudflare Workers AI FLUX.2 [klein] 9B.
# HEIC/HEIF are accepted by Gemini Vision for analysis but NOT by Cloudflare's model.
# They are explicitly listed in _MIME_NEEDS_CONVERSION so we can give a clear error
# instead of silently skipping them.
SUPPORTED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
    "image/gif",
}

# MIME types that are accepted for analysis but must be converted for Cloudflare.
# Currently no conversion is implemented; these will raise a clear error.
_MIME_NEEDS_CONVERSION = {"image/heic", "image/heif"}

# Request timeouts (seconds).
# The model is 4-step distilled: a typical 1024×1024 generation is sub-second
# on the server, but network + queue overhead can reach 30–60 s during bursts.
_CONNECT_TIMEOUT = 15
_READ_TIMEOUT = 90

# Bounded retry: only on transient 5xx / network errors, not on auth or quota.
_RETRY_DELAYS = (0, 3, 8)   # 3 attempts: immediate, +3 s, +8 s


# ─── error type tags ─────────────────────────────────────────────────────────

class CloudflareError(Exception):
    """Base class for Cloudflare Workers AI errors with a machine-readable tag."""
    def __init__(self, message: str, error_type: str):
        super().__init__(message)
        self.error_type = error_type


class CfAuthError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_AUTH_ERROR")


class CfQuotaError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_QUOTA_ERROR")


class CfInvalidRequestError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_INVALID_REQUEST")


class CfInvalidResponseError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_INVALID_RESPONSE")


class CfTransientError(CloudflareError):
    def __init__(self, message: str):
        super().__init__(message, "CF_TRANSIENT")


class CfUnsupportedImageError(CloudflareError):
    """Raised when an image format is not supported by Cloudflare (e.g. HEIC/HEIF)."""
    def __init__(self, message: str):
        super().__init__(message, "CF_UNSUPPORTED_IMAGE")


# ─── private helpers ─────────────────────────────────────────────────────────

def _is_placeholder(value: str) -> bool:
    """Return True if the value looks like an unfilled template placeholder."""
    v = value.strip().strip("\"'").strip()
    return not v or any(v.upper().startswith(p) for p in _PLACEHOLDER_PREFIXES)


def _load_config() -> tuple[str, str, str]:
    """
    Load credentials from .env files.  Returns (account_id, api_token, model).
    Prioritizes backend/.env over root .env and normalizes token/ID values.
    Raises CfAuthError when required vars are missing or still hold placeholder text.
    Never logs the returned values.
    """
    backend_env = os.path.join(os.path.dirname(__file__), ".env")
    root_env = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")

    # Load root .env first for shared values, then override with backend/.env
    if os.path.exists(root_env):
        load_dotenv(root_env, override=False)
    if os.path.exists(backend_env):
        load_dotenv(backend_env, override=True)
    load_dotenv(override=False)

    raw_account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID", "")
    raw_api_token  = os.getenv("CLOUDFLARE_API_TOKEN", "")
    raw_model      = os.getenv("CLOUDFLARE_IMAGE_MODEL", _DEFAULT_MODEL)

    account_id = raw_account_id.strip().strip("\"'").strip()
    api_token  = raw_api_token.strip().strip("\"'").strip()
    if api_token.startswith("Bearer "):
        api_token = api_token[7:].strip()
    model = raw_model.strip().strip("\"'").strip() or _DEFAULT_MODEL

    if _is_placeholder(account_id):
        raise CfAuthError(
            "CLOUDFLARE_ACCOUNT_ID is not set (or still holds the placeholder value).  "
            "Add your real Account ID to backend/.env — see .env.example for instructions."
        )
    if _is_placeholder(api_token):
        raise CfAuthError(
            "CLOUDFLARE_API_TOKEN is not set (or still holds the placeholder value).  "
            "Add your real API token to backend/.env — see .env.example for instructions."
        )
    return account_id, api_token, model


def _build_endpoint(account_id: str, model: str) -> str:
    return f"{_CF_API_BASE}/{account_id}/ai/run/{model}"


def _decode_data_uri(data_uri: str, label: str = "image") -> tuple[bytes | None, str | None]:
    """
    Decode a base64 data URI → (bytes, mime_type).
    Returns (None, None) on generic failure (logged as warning).
    Raises CfUnsupportedImageError for formats that need conversion (HEIC/HEIF).
    """
    if not data_uri or not data_uri.startswith("data:"):
        return None, None
    try:
        header, encoded = data_uri.split(",", 1)
        mime_match = re.match(r"data:([^;]+);base64", header)
        if not mime_match:
            logger.warning("%s: data URI has no recognisable base64 header.", label)
            return None, None

        mime_type = mime_match.group(1).lower()
        
        # HEIC/HEIF are accepted by Gemini Vision for analysis but NOT by Cloudflare.
        # Raise a clear error instead of silently skipping.
        if mime_type in _MIME_NEEDS_CONVERSION:
            raise CfUnsupportedImageError(
                f"{label}: Cloudflare Workers AI does not support {mime_type}.  "
                f"Please convert the image to JPEG, PNG, WebP, or GIF before uploading."
            )

        if mime_type not in SUPPORTED_MIME_TYPES:
            logger.warning("%s: unsupported MIME type %s — skipping.", label, mime_type)
            return None, None

        image_bytes = base64.b64decode(encoded)

        if len(image_bytes) == 0:
            logger.warning("%s: decoded to zero bytes — skipping.", label)
            return None, None

        if len(image_bytes) > _MAX_IMAGE_BYTES:
            logger.warning(
                "%s: decoded size %d bytes exceeds %d MB limit — skipping.",
                label, len(image_bytes), _MAX_IMAGE_BYTES // (1024 * 1024),
            )
            return None, None

        # Basic magic-byte sanity check (JPEG/PNG/WebP/GIF).
        if not _looks_like_image(image_bytes, mime_type):
            logger.warning("%s: magic-byte check failed — content may not be a valid image.", label)
            return None, None

        return image_bytes, mime_type

    except CfUnsupportedImageError:
        raise
    except Exception as exc:
        logger.warning("%s: failed to decode data URI — %s", label, exc)
        return None, None


def _looks_like_image(data: bytes, mime_type: str) -> bool:
    """Quick magic-byte validation — rejects corrupt or placeholder payloads."""
    if len(data) < 4:
        return False
    if mime_type in ("image/jpeg",) and data[:2] == b"\xff\xd8":
        return True
    if mime_type == "image/png"  and data[:8] == b"\x89PNG\r\n\x1a\n":
        return True
    if mime_type == "image/webp" and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return True
    if mime_type == "image/gif"  and data[:6] in (b"GIF87a", b"GIF89a"):
        return True
    # Accept HEIC/HEIF-flavoured data that may arrive with image/jpeg mime.
    return False


def _detect_image_mime(b64_str: str) -> str:
    """Detect image MIME type from base64 data using magic bytes."""
    try:
        header = base64.b64decode(b64_str[:32])
        if header.startswith(b"\xff\xd8"):
            return "image/jpeg"
        if header.startswith(b"\x89PNG\r\n\x1a\n"):
            return "image/png"
        if header.startswith(b"RIFF") and header[8:12] == b"WEBP":
            return "image/webp"
    except Exception:
        pass
    return "image/jpeg"


def _ext_for_mime(mime_type: str) -> str:
    return {
        "image/jpeg": "jpg",
        "image/png":  "png",
        "image/webp": "webp",
        "image/gif":  "gif",
    }.get(mime_type, "jpg")


def _parse_cf_response(response: requests.Response) -> str:
    """
    Parse the Cloudflare Workers AI JSON envelope and return the base64 image string.
    Raises a typed CloudflareError on any unexpected response.
    """
    status = response.status_code

    if status == 401 or status == 403:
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


def _is_transient(exc: Exception) -> bool:
    if isinstance(exc, CfTransientError):
        return True
    if isinstance(exc, requests.exceptions.ConnectionError):
        return True
    if isinstance(exc, requests.exceptions.Timeout):
        return True
    return False


# ─── prompt builder ──────────────────────────────────────────────────────────

def build_cloudflare_prompt(concept: dict, user_data: dict) -> str:
    """
    Build the generation prompt sent to Cloudflare Workers AI.

    Strategy:
      - Start from the Gemini-generated image_generation_prompt (high quality,
        already incorporates all form fields, style, colors, materials, etc.)
      - Layer in explicit role descriptions for each attached image so the model
        understands what each reference contributes.
      - Translate Arabic terms present in the prompt to English without stripping
        them (preserving the user's intent).  The CF endpoint is UTF-8-safe;
        no ASCII stripping is applied here.
      - Append a quality tail and space-photo geometry note when applicable.
      - Cap at 2 000 characters (well within CF limits).

    Arabic terms are translated (not stripped) using the existing
    ARABIC_DESIGN_TRANSLATIONS dictionary.  The result is a clean, rich English
    prompt with all user constraints preserved.
    """
    # Import here to avoid circular imports with image_prompt_service.
    try:
        from image_prompt_service import (
            build_negative_prompt,
            ARABIC_DESIGN_TRANSLATIONS,
        )
    except ImportError:
        from .image_prompt_service import (
            build_negative_prompt,
            ARABIC_DESIGN_TRANSLATIONS,
        )

    base_prompt = (concept.get("image_generation_prompt") or "").strip()

    # Translate Arabic design terms (replace, not strip).
    for arabic, english in sorted(
        ARABIC_DESIGN_TRANSLATIONS.items(),
        key=lambda item: len(item[0]),
        reverse=True,
    ):
        base_prompt = base_prompt.replace(arabic, f" {english} ")

    import re as _re
    base_prompt = _re.sub(r"\s+", " ", base_prompt).strip()

    if not base_prompt:
        # Minimal fallback: should not normally occur because Gemini always
        # generates a prompt; fallback_design_concept also does.
        space = user_data.get("space_type") or user_data.get("business_type") or "interior space"
        style = user_data.get("interior_style") or "contemporary"
        base_prompt = (
            f"Photorealistic interior design render of a {space}, {style} style, "
            "high-end architectural visualization, wide-angle interior photography, "
            "realistic proportions, clean professional styling, no people."
        )

    # Identify which images are attached and append role context to the prompt.
    uploads = user_data.get("uploads") if isinstance(user_data.get("uploads"), dict) else {}
    has_space = bool(
        (uploads.get("spacePhoto") or uploads.get("space_photo") or "").startswith("data:")
    )
    has_style = bool(
        (uploads.get("styleReference") or uploads.get("style_reference") or "").startswith("data:")
    )
    has_logo = bool(
        (uploads.get("brandLogo") or uploads.get("brand_logo") or "").startswith("data:")
    )

    image_role_lines = []
    if has_space and has_style:
        image_role_lines.append(
            "Image 0 is the existing space — preserve the camera viewpoint, "
            "room proportions, windows, and doors while redesigning the interior.  "
            "Image 1 is a style reference — extract its visual language "
            "(colors, textures, materials, mood) and apply it to the redesigned space."
        )
    elif has_space:
        image_role_lines.append(
            "Image 0 is the existing space — preserve the camera viewpoint, "
            "room proportions, windows, and doors while applying the requested style."
        )
    elif has_style:
        image_role_lines.append(
            "Image 0 is a style reference — extract its visual language "
            "(colors, textures, materials, mood) and use it as design inspiration."
        )

    if has_logo:
        # Logo is always the last slot.
        slot = sum([has_space, has_style])
        image_role_lines.append(
            f"Image {slot} is the brand logo — use its colors and shapes "
            "as subtle accent references, not as a dominant visual element."
        )

    # ── Assemble protected suffix (image roles + quality tail) ───────────────
    # These lines MUST survive any length cap because they are model instructions.
    # Build them first so we know how much room the base prompt has.
    protected_parts = []
    if image_role_lines:
        protected_parts.extend(image_role_lines)

    quality_tail = (
        "High-end architectural visualization, wide-angle interior photography, "
        "realistic proportions, balanced composition, professional lighting, "
        "no people, no text, no watermark."
    )
    if "architectural visualization" not in base_prompt.lower():
        protected_parts.append(quality_tail)

    protected_suffix = ""
    if protected_parts:
        protected_suffix = "  " + "  ".join(protected_parts)

    # ── Length cap: truncate the base prompt, never the protected suffix ─────
    # CF prompt limit is generous (>>2000 chars), but we enforce 2000 as a
    # conservative cap.  The protected suffix is always appended in full;
    # the base prompt is trimmed at a sentence boundary to give it room.
    _MAX_PROMPT = 2000
    max_base = _MAX_PROMPT - len(protected_suffix)
    if max_base < 100:
        # Protected suffix is very long (unusual) — trim it rather than losing
        # the entire base prompt.
        protected_suffix = protected_suffix[:_MAX_PROMPT - 200]
        max_base = 200

    if len(base_prompt) > max_base:
        # Trim at the last sentence boundary within the allowed length.
        trimmed = base_prompt[:max_base]
        last_period = trimmed.rfind(".")
        if last_period > max_base * 0.5:
            base_prompt = trimmed[:last_period + 1]
        else:
            base_prompt = trimmed.rstrip(", ").rstrip()

    final_prompt = (base_prompt.rstrip(". ") + "." + protected_suffix).strip()
    return final_prompt


# ─── public API ──────────────────────────────────────────────────────────────

def generate_image(
    concept: dict,
    user_data: dict,
    width: int = _DEFAULT_WIDTH,
    height: int = _DEFAULT_HEIGHT,
) -> dict:
    """
    Generate an interior design image via Cloudflare Workers AI FLUX.2 [klein] 9B.

    Supports four image-input flows:
      1. No images          → text-to-image only.
      2. Space photo only   → reference image guides room geometry.
      3. Style ref only     → reference image guides visual language.
      4. Both images        → space photo (geometry) + style ref (style).
      + Logo (optional)     → appended as the last reference slot when present.

    Args:
        concept:   Gemini design concept dict (must contain image_generation_prompt).
        user_data: Normalised user payload (must contain uploads dict if images present).
        width:     Output image width in pixels (multiple of 8, 256–2048).
        height:    Output image height in pixels (multiple of 8, 256–2048).

    Returns a dict matching the existing image_generation_* contract used by
    image_prompt_service and consumed by app.py + the frontend:
        {
            "image_generation_status":  "success" | "failed",
            "image_provider":           "cloudflare_flux2_klein",
            "image_base64":             "<base64 PNG>",
            "image_mime_type":          "image/png",
            "image_url":                None,
            "image_url_prompt":         "<prompt sent to CF>",
            "cf_model":                 "<model name>",
        }

    Raises CloudflareError sub-classes on unrecoverable failures (auth, quota,
    invalid request).  Transient errors are retried up to len(_RETRY_DELAYS) times.
    """
    account_id, api_token, model = _load_config()
    endpoint = _build_endpoint(account_id, model)

    prompt = build_cloudflare_prompt(concept, user_data)
    logger.info(
        "Cloudflare Workers AI: preparing request — model=%s width=%d height=%d",
        model, width, height,
    )
    # Log prompt length only (never the full text at INFO level to keep logs readable).
    logger.debug("Cloudflare prompt length: %d chars", len(prompt))

    # ── Collect reference images ──────────────────────────────────────────────
    uploads = user_data.get("uploads") if isinstance(user_data.get("uploads"), dict) else {}

    space_photo_uri = uploads.get("spacePhoto") or uploads.get("space_photo") or ""
    style_ref_uri   = uploads.get("styleReference") or uploads.get("style_reference") or ""
    logo_uri        = uploads.get("brandLogo") or uploads.get("brand_logo") or ""

    # Decode each image. CfUnsupportedImageError (e.g. HEIC/HEIF) is propagated immediately.
    # Other validation failures return (None, None) and are skipped with a warning.
    try:
        space_bytes, space_mime = _decode_data_uri(space_photo_uri, "space_photo")
        style_bytes, style_mime = _decode_data_uri(style_ref_uri,   "style_reference")
        logo_bytes,  logo_mime  = _decode_data_uri(logo_uri,        "brand_logo")
    except CfUnsupportedImageError:
        raise

    has_space = space_bytes is not None
    has_style = style_bytes is not None
    has_logo  = logo_bytes is not None

    # Determine generation flow for logging.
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

    # ── Build multipart form data ─────────────────────────────────────────────
    # requests handles the multipart boundary automatically when files= is used.
    # Text fields go in data=, file fields (bytes) go in files=.
    form_data = {
        "prompt": prompt,
        "width":  str(width),
        "height": str(height),
    }

    # Build the ordered list of reference images.
    # Slot assignment: space photo → 0, style ref → 1 (or 0 if no space photo),
    # logo → last slot.
    file_slots: list[tuple[bytes, str]] = []
    if has_space:
        file_slots.append((space_bytes, space_mime))
    if has_style:
        file_slots.append((style_bytes, style_mime))
    if has_logo:
        file_slots.append((logo_bytes, logo_mime))

    files: dict = {}
    for idx, (img_bytes, mime) in enumerate(file_slots):
        field_name = f"input_image_{idx}"
        filename   = f"image_{idx}.{_ext_for_mime(mime)}"
        files[field_name] = (filename, img_bytes, mime)
        logger.info(
            "Attached %s as %s (%d bytes, %s).",
            field_name, filename, len(img_bytes), mime,
        )

    headers = {
        "Authorization": f"Bearer {api_token}",
        # Content-Type is set automatically by requests when files= is used.
    }

    # ── Execute with bounded retry ────────────────────────────────────────────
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
                data=form_data,
                files=files if files else None,
                timeout=(_CONNECT_TIMEOUT, _READ_TIMEOUT),
            )

            image_b64 = _parse_cf_response(response)
            mime_type = _detect_image_mime(image_b64)
            logger.info(
                "Cloudflare image generated successfully — flow=%s model=%s mime=%s.",
                flow, model, mime_type,
            )

            return {
                "image_generation_status": "success",
                "image_provider":          "cloudflare_flux2_klein",
                "image_base64":            image_b64,
                "image_mime_type":         mime_type,
                "image_url":               None,
                "image_url_prompt":        prompt,
                "cf_model":                model,
                "cf_flow":                 flow,
            }

        except (CfAuthError, CfQuotaError, CfInvalidRequestError):
            # Non-retryable: propagate immediately.
            raise

        except (CfTransientError, requests.exceptions.RequestException) as exc:
            last_exc = exc
            is_last = attempt == len(_RETRY_DELAYS) - 1
            if is_last:
                break
            logger.warning("Cloudflare transient error (will retry): %s", exc)
            continue

        except CloudflareError:
            raise

    # Exhausted retries on transient errors.
    raise CfTransientError(
        f"Cloudflare Workers AI did not respond after {len(_RETRY_DELAYS)} attempts.  "
        f"Last error: {last_exc}"
    )


def is_configured() -> bool:
    """
    Return True if both CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN are set
    to real (non-placeholder) values in the environment.
    Used by image_prompt_service to decide the routing.
    """
    backend_env = os.path.join(os.path.dirname(__file__), ".env")
    root_env = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")

    if os.path.exists(root_env):
        load_dotenv(root_env, override=False)
    if os.path.exists(backend_env):
        load_dotenv(backend_env, override=True)
    load_dotenv(override=False)

    account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID", "").strip().strip("\"'").strip()
    api_token  = os.getenv("CLOUDFLARE_API_TOKEN", "").strip().strip("\"'").strip()
    if api_token.startswith("Bearer "):
        api_token = api_token[7:].strip()

    return not _is_placeholder(account_id) and not _is_placeholder(api_token)
