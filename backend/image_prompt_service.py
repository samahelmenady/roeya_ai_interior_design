import base64
import logging
import os
import random
import re
import unicodedata
from urllib.parse import quote

import requests

logger = logging.getLogger(__name__)

POLLINATIONS_BASE_URL = "https://image.pollinations.ai/prompt"
PROMPT_QUALITY_INSTRUCTION = (
    "Photorealistic interior design render, high-end architectural visualization, "
    "realistic proportions, wide-angle interior photography, professional lighting, "
    "balanced composition, clean realistic interior styling, no people."
)
POLLINATIONS_FALLBACK_PROMPT = (
    "photorealistic modern bedroom interior design, blue and white color palette, "
    "light wood furniture, bed, desk, chair, wall art paintings, relaxing warm LED "
    "lighting, inspired by the sea, high-end architectural visualization, wide-angle "
    "interior photography, realistic proportions, no people"
)
ARABIC_DESIGN_TRANSLATIONS = {
    "مستوحى من البحر": "inspired by the sea",
    "إضاءة للاسترخاء": "relaxing warm lighting",
    "إضاءة هادئة": "soft relaxing lighting",
    "غرفة معيشة": "living room",
    "صالون": "living room",
    "غرفة نوم": "bedroom",
    "مطبخ": "kitchen",
    "حمام": "bathroom",
    "ازرق": "blue", "أزرق": "blue",
    "احمر": "red", "أحمر": "red",
    "ابيض": "white", "أبيض": "white",
    "بيج": "beige",
    "خشب": "wood",
    "خشب فاتح": "light wood",
    "فاتح": "light",
    "سرير": "bed",
    "مكتب": "desk",
    "كرسي": "chair",
    "كنبة": "sofa",
    "طاولة": "table",
    "لوحات": "wall art paintings",
    "البحر": "sea",
    "فندق": "hotel",
    "فاخر": "luxury",
    "مودرن": "modern",
}


def _flatten_to_text(value):
    if value in (None, "", [], {}):
        return ""
    if isinstance(value, list):
        return ", ".join(_flatten_to_text(item) for item in value if _flatten_to_text(item))
    if isinstance(value, dict):
        parts = []
        for key, item in value.items():
            text = _flatten_to_text(item)
            if text:
                parts.append(f"{key}: {text}")
        return ", ".join(parts)
    return str(value).strip()


def _join_terms(terms):
    terms = [term for term in terms if term]
    if not terms:
        return ""
    if len(terms) == 1:
        return terms[0]
    return ", ".join(terms[:-1]) + f" and {terms[-1]}"


def build_negative_prompt():
    """Shared negative prompt for image model integrations."""
    return (
        "distorted furniture, unrealistic proportions, cluttered layout, bad lighting, "
        "extra doors, extra windows, low quality render, cartoon style, messy layout, "
        "warped perspective, duplicate objects, unusable circulation, overdecorated space, "
        "blurry image, watermark, text, logo overload, cluttered space"
    )


def required_response_schema():
    return {
        "project_type": "string",
        "space_type": "string",
        "design_brief": "string",
        "concept_summary": "string",
        "style_direction": "string",
        "mood": "string",
        "color_palette": [
            {
                "name": "string",
                "hex": "string",
                "usage": "string",
            }
        ],
        "materials": [
            {
                "name": "string",
                "usage": "string",
            }
        ],
        "furniture_suggestions": ["string"],
        "lighting_suggestions": ["string"],
        "layout_suggestions": ["string"],
        "image_generation_prompt": "string",
        "negative_prompt": "string",
    }


def _has_quality_instruction(prompt):
    lowered = prompt.lower()
    return all(
        term in lowered
        for term in ("photorealistic", "architectural visualization", "wide-angle")
    )


def _finalize_pollinations_prompt(image_prompt: str, negative_prompt: str = "") -> str:
    final_prompt = (image_prompt or "").strip()
    if not final_prompt:
        raise ValueError("No image prompt was provided.")

    if not _has_quality_instruction(final_prompt):
        final_prompt = f"{final_prompt} {PROMPT_QUALITY_INSTRUCTION}"

    if negative_prompt and negative_prompt.strip():
        final_prompt = f"{final_prompt} Avoid: {negative_prompt.strip()}."

    return final_prompt


def _ascii_only(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text or "")
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    return re.sub(r"\s+", " ", ascii_text).strip()


def _translate_arabic_design_terms(text: str) -> str:
    translated = text or ""
    for arabic, english in sorted(
        ARABIC_DESIGN_TRANSLATIONS.items(),
        key=lambda item: len(item[0]),
        reverse=True,
    ):
        translated = translated.replace(arabic, f" {english} ")
    return re.sub(r"\s+", " ", translated).strip()


def _strip_upload_placeholders(text: str) -> str:
    patterns = (
        r"uploads?:\s*[^.]*placeholder[^.]*\.",
        r"upload ui exists[^.]*\.",
        r"imagesprovided:\s*[^.]*\.",
        r"status:\s*placeholder_only[^.]*\.",
        r"raw upload[^.]*\.",
    )
    cleaned = text
    for pattern in patterns:
        cleaned = re.sub(pattern, " ", cleaned, flags=re.IGNORECASE)
    return cleaned


def _trim_to_sentence_boundary(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    trimmed = text[:max_chars].rsplit(" ", 1)[0].strip(" ,;:-")
    sentence_end = max(trimmed.rfind("."), trimmed.rfind(";"))
    if sentence_end > max_chars * 0.65:
        trimmed = trimmed[:sentence_end + 1]
    return trimmed.strip()


def build_pollinations_safe_prompt(concept: dict, user_data: dict, max_chars: int = 600) -> str:
    def _translate(text_value):
        return _translate_arabic_design_terms(str(text_value or "")).strip()

    space_type = _translate(concept.get("space_type"))
    style = _translate(concept.get("style_direction"))
    mood = _translate(concept.get("mood"))

    preferred_colors = [_translate(c) for c in concept.get("preferred_colors", [])]
    colors_to_avoid = [_translate(c) for c in concept.get("colors_to_avoid", [])]

    materials_list = concept.get("materials", [])
    if materials_list and isinstance(materials_list[0], dict):
        materials = [_translate(m.get("name")) for m in materials_list]
    else:
        materials = [_translate(m) for m in materials_list]

    furniture = _translate(_flatten_to_text(concept.get("furniture_suggestions")))
    lighting = _translate(_flatten_to_text(concept.get("lighting_suggestions")))
    inspiration = _translate(user_data.get("personal_inspiration"))

    # ── Image-analysis enrichment signals ────────────────────────────────────
    # These are plain-text values extracted from the uploaded images by
    # image_analysis_service and merged into user_data before this point.
    # They enrich the Pollinations prompt without adding new dependencies.
    detected_style = _translate(user_data.get("detected_style") or "")
    style_palette = _translate(user_data.get("style_palette") or "")
    style_mood = _translate(user_data.get("style_mood") or "")
    style_summary = _translate(user_data.get("style_summary") or "")
    detected_room = _translate(user_data.get("detected_room_type") or "")
    space_notes = _translate(user_data.get("space_notes") or "")
    detected_materials = _translate(user_data.get("style_materials") or "")

    # Resolve effective style and room type (prefer explicit user choices,
    # fall back to image-analysis detections).
    effective_style = style or detected_style
    effective_room = space_type or detected_room
    effective_mood = mood or style_mood

    prompt_parts = [f"Photorealistic interior design render of a {effective_room or 'interior space'}"]
    if effective_style:
        prompt_parts.append(f"{effective_style} style")
    if effective_mood:
        prompt_parts.append(f"{effective_mood} atmosphere")

    color_parts = []
    if preferred_colors:
        color_parts.append(f"color palette: {_join_terms(preferred_colors)}")
    if colors_to_avoid:
        color_parts.append(f"avoid using {_join_terms(colors_to_avoid)}")
    if color_parts:
        prompt_parts.append(", ".join(color_parts))

    if materials:
        prompt_parts.append(f"materials: {_join_terms(materials)}")
    if furniture:
        prompt_parts.append(f"furniture: {furniture}")
    if lighting:
        prompt_parts.append(f"lighting: {lighting}")
    if inspiration:
        prompt_parts.append(f"inspired by {inspiration}, translated into a tasteful interior design concept")

    # Enrich with image-analysis signals when available.
    # Prefer the concept's processed values; fall back to raw detections.
    if style_palette and not preferred_colors:
        prompt_parts.append(f"color palette inspired by: {style_palette}")
    if style_summary:
        prompt_parts.append(f"design language: {style_summary}")
    if detected_materials and not materials:
        prompt_parts.append(f"reference materials: {detected_materials}")
    if space_notes:
        prompt_parts.append(f"spatial context: {space_notes}")

    quality_words = (
        "high-end architectural visualization, wide-angle interior photography, "
        "realistic proportions, balanced composition, professional lighting, "
        "clean interior styling, no people, no text, no watermark"
    )

    safe_prompt = ", ".join(p.strip(" .,") for p in prompt_parts if p and p.strip(" .,"))
    safe_prompt = f"{safe_prompt}, {quality_words}"
    safe_prompt = _ascii_only(safe_prompt)
    safe_prompt = re.sub(r"\s+", " ", safe_prompt).strip()

    if len(safe_prompt) < 50:
        return POLLINATIONS_FALLBACK_PROMPT

    return _trim_to_sentence_boundary(safe_prompt, max_chars)


def _pollinations_generate(concept: dict, user_data: dict) -> dict:
    """
    Generate via Pollinations.ai (free, text-only, no image inputs).

    DEV-ONLY helper — NOT called by generate_design_image (the production router).
    May be invoked directly for local testing or CLI scripts.  Stability AI is
    disabled in automatic routing; Pollinations is NOT a fallback in production.
    """
    image_url = None
    image_url_prompt = None

    image_generation_prompt = concept.get("image_generation_prompt", "")
    negative_prompt = concept.get("negative_prompt", "")

    final_prompt_for_log = _finalize_pollinations_prompt(image_generation_prompt, negative_prompt)
    image_url_prompt = build_pollinations_safe_prompt(concept, user_data)

    encoded_prompt = quote(image_url_prompt, safe="")
    seed = random.randint(1, 999999999)
    image_url = (
        f"{POLLINATIONS_BASE_URL}/{encoded_prompt}"
        f"?width=768&height=768&nologo=true&enhance=true&seed={seed}"
    )

    logger.info("Using image provider: pollinations")
    logger.debug("Final image prompt preview: %s", final_prompt_for_log[:800])
    logger.debug("Pollinations safe prompt: %s", image_url_prompt)
    logger.debug("Pollinations safe prompt length: %d", len(image_url_prompt))

    response = requests.get(image_url, timeout=90)
    logger.info("Pollinations fetch status: %d", response.status_code)
    response.raise_for_status()

    content_type = response.headers.get("Content-Type")
    if not (content_type and content_type.startswith("image/")):
        raise ValueError(
            f"Expected an image from Pollinations, but received content type: {content_type}"
        )

    image_base64 = base64.b64encode(response.content).decode("utf-8")
    logger.info("Pollinations image encoded (base64 length: %d)", len(image_base64))

    return {
        "image_generation_status": "success",
        "image_provider": "pollinations",
        "image_url": image_url,
        "image_url_prompt": image_url_prompt,
        "image_base64": image_base64,
        "image_mime_type": content_type,
    }


def generate_design_image(concept: dict, user_data: dict) -> dict:
    """
    Generate a design image via Cloudflare Workers AI (FLUX.2 [klein] 9B).

    Provider policy (strict):
      • Cloudflare Workers AI is the SOLE automatic provider.
        It activates when CLOUDFLARE_ACCOUNT_ID + CLOUDFLARE_API_TOKEN are both
        set to real (non-placeholder) values in the environment.
      • If Cloudflare is not configured → clear "not configured" error.
        No automatic fallback to any other provider.
      • If Cloudflare fails (auth, quota, transient) → error is surfaced.
        Uploaded images are NEVER discarded to silently produce a text-only result.
      • Stability AI is DISABLED in automatic routing.
        It must be integrated explicitly if ever needed as an opt-in paid tier.
      • Pollinations is REMOVED from automatic routing.
        It may still be used for local development by calling _pollinations_generate
        directly — it is not invoked here without an explicit operator decision.

    Returns a dict with these guaranteed keys:
        image_generation_status : "success" | "failed"
        image_provider          : str
        image_base64            : str | None
        image_mime_type         : str | None
        image_url               : None  (CF returns bytes, not a URL)
        image_url_prompt        : str
        image_generation_error  : str   (only on failure)
        error_type              : str   (only on failure)
    """
    # ── Import Cloudflare service (graceful if file is missing) ───────────────
    try:
        from cloudflare_service import (
            generate_image as cf_generate,
            is_configured as cf_is_configured,
            CfAuthError,
            CfQuotaError,
            CfInvalidRequestError,
            CfTransientError,
            CfInvalidResponseError,
        )
        cf_available = True
    except ImportError:
        cf_available = False

    # Prompt text used in error responses (safe — no base64 or secrets).
    image_url_prompt = build_pollinations_safe_prompt(concept, user_data)

    # ── Guard: Cloudflare must be configured ─────────────────────────────────
    if not cf_available or not cf_is_configured():
        logger.error(
            "Cloudflare Workers AI is not configured.  "
            "Set CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN in backend/.env."
        )
        return {
            "image_generation_status": "failed",
            "image_provider": "cloudflare_flux2_klein",
            "image_base64": None,
            "image_mime_type": None,
            "image_url": None,
            "image_url_prompt": image_url_prompt,
            "image_generation_error": (
                "Image generation is not configured.  "
                "Add CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN to backend/.env.  "
                "See backend/.env.example for setup instructions."
            ),
            "error_type": "CF_NOT_CONFIGURED",
        }

    # ── Call Cloudflare — handle every error class distinctly ─────────────────
    uploads = user_data.get("uploads") if isinstance(user_data.get("uploads"), dict) else {}
    has_uploads = bool(
        uploads.get("spacePhoto") or uploads.get("space_photo")
        or uploads.get("styleReference") or uploads.get("style_reference")
        or uploads.get("brandLogo") or uploads.get("brand_logo")
    )

    try:
        logger.info("Routing image generation to Cloudflare Workers AI.")
        return cf_generate(concept, user_data)

    except CfAuthError as exc:
        logger.error("Cloudflare auth error — check credentials: %s", exc)
        return {
            "image_generation_status": "failed",
            "image_provider": "cloudflare_flux2_klein",
            "image_base64": None,
            "image_mime_type": None,
            "image_url": None,
            "image_url_prompt": image_url_prompt,
            "image_generation_error": str(exc),
            "error_type": "CF_AUTH_ERROR",
        }

    except CfQuotaError as exc:
        logger.warning("Cloudflare daily Neurons quota exhausted: %s", exc)
        return {
            "image_generation_status": "failed",
            "image_provider": "cloudflare_flux2_klein",
            "image_base64": None,
            "image_mime_type": None,
            "image_url": None,
            "image_url_prompt": image_url_prompt,
            "image_generation_error": str(exc),
            "error_type": "CF_QUOTA_ERROR",
        }

    except CfInvalidRequestError as exc:
        logger.error("Cloudflare rejected the request: %s", exc)
        return {
            "image_generation_status": "failed",
            "image_provider": "cloudflare_flux2_klein",
            "image_base64": None,
            "image_mime_type": None,
            "image_url": None,
            "image_url_prompt": image_url_prompt,
            "image_generation_error": str(exc),
            "error_type": "CF_INVALID_REQUEST",
        }

    except (CfTransientError, CfInvalidResponseError, Exception) as exc:
        # Transient or unexpected error after all retries.
        # Uploaded images are NEVER silently discarded.
        error_type = getattr(exc, "error_type", "CF_TRANSIENT")
        if has_uploads:
            msg = (
                f"Cloudflare generation failed.  "
                f"Uploaded images were NOT discarded — no text-only fallback was attempted.  "
                f"Error: {exc}"
            )
        else:
            msg = f"Cloudflare generation failed: {exc}"
        logger.warning("Cloudflare error (flow=uploads=%s): %s", has_uploads, exc)
        return {
            "image_generation_status": "failed",
            "image_provider": "cloudflare_flux2_klein",
            "image_base64": None,
            "image_mime_type": None,
            "image_url": None,
            "image_url_prompt": image_url_prompt,
            "image_generation_error": msg,
            "error_type": error_type,
        }

