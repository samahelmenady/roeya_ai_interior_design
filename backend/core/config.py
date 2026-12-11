"""Centralized environment and path configuration for ROEYA backend."""

from __future__ import annotations

import os
from dotenv import load_dotenv

BACKEND_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT_DIR = os.path.dirname(BACKEND_DIR)
FRONTEND_DIR = os.path.join(ROOT_DIR, "frontend")

DATA_IKEA_DIR = os.path.join(ROOT_DIR, "data")
MODELS_DIR = os.path.join(ROOT_DIR, "models")

DEFAULT_GEMINI_TEXT_MODEL = "gemini-2.5-flash"
DEFAULT_GEMINI_VISION_MODEL = "gemini-2.5-flash"
DEFAULT_CLOUDFLARE_IMAGE_MODEL = "@cf/black-forest-labs/flux-2-klein-9b"
DEFAULT_OPENROUTER_IMAGE_MODEL = "bytedance-seed/seedream-5-0-flash"
DEFAULT_OPENROUTER_IMAGE_RESOLUTION = "1K"
DEFAULT_OPENROUTER_IMAGE_ASPECT_RATIO = "4:3"
DEFAULT_OPENROUTER_IMAGE_OUTPUT_FORMAT = "png"
DEFAULT_OPENROUTER_TIMEOUT_SECONDS = 180
DEFAULT_OPENROUTER_DOWNLOAD_TIMEOUT_SECONDS = 45

_PLACEHOLDER_PREFIXES = ("YOUR_", "PLACEHOLDER", "<", "TODO", "CHANGE_ME")


def load_env() -> None:
    """Load root .env first, then override with backend/.env."""
    root_env = os.path.join(ROOT_DIR, ".env")
    backend_env = os.path.join(BACKEND_DIR, ".env")
    if os.path.exists(root_env):
        load_dotenv(root_env, override=True)
    if os.path.exists(backend_env):
        load_dotenv(backend_env, override=True)
    load_dotenv(override=False)


def is_placeholder(value: str) -> bool:
    """Return True if value is empty or looks like an unfilled template placeholder."""
    v = (value or "").strip().strip("\"'").strip()
    return not v or any(v.upper().startswith(p) for p in _PLACEHOLDER_PREFIXES)


def get_gemini_api_key() -> str:
    load_env()
    return (os.getenv("GEMINI_API_KEY") or "").strip()


def get_gemini_text_model() -> str:
    load_env()
    return (os.getenv("GEMINI_TEXT_MODEL") or DEFAULT_GEMINI_TEXT_MODEL).strip()


def get_gemini_vision_model() -> str:
    load_env()
    return (os.getenv("GEMINI_VISION_MODEL") or DEFAULT_GEMINI_VISION_MODEL).strip()


def get_cloudflare_raw_config() -> tuple[str, str, str]:
    """Return normalized (account_id, api_token, model) from environment."""
    load_env()
    account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID", "").strip().strip("\"'").strip()
    api_token = os.getenv("CLOUDFLARE_API_TOKEN", "").strip().strip("\"'").strip()
    if api_token.startswith("Bearer "):
        api_token = api_token[7:].strip()
    model = (
        os.getenv("CLOUDFLARE_IMAGE_MODEL", DEFAULT_CLOUDFLARE_IMAGE_MODEL)
        .strip()
        .strip("\"'")
        .strip()
        or DEFAULT_CLOUDFLARE_IMAGE_MODEL
    )
    return account_id, api_token, model


def get_openrouter_api_key() -> str:
    load_env()
    val = (os.getenv("OPENROUTER_API_KEY") or "").strip().strip("\"'").strip()
    if val.startswith("Bearer "):
        val = val[7:].strip()
    return "" if is_placeholder(val) else val


def get_openrouter_image_model() -> str:
    load_env()
    return (
        (os.getenv("OPENROUTER_IMAGE_MODEL") or DEFAULT_OPENROUTER_IMAGE_MODEL)
        .strip()
        .strip("\"'")
        .strip()
        or DEFAULT_OPENROUTER_IMAGE_MODEL
    )


def get_openrouter_image_config() -> dict:
    load_env()
    resolution = (os.getenv("OPENROUTER_IMAGE_RESOLUTION") or DEFAULT_OPENROUTER_IMAGE_RESOLUTION).strip() or DEFAULT_OPENROUTER_IMAGE_RESOLUTION
    aspect_ratio = (os.getenv("OPENROUTER_IMAGE_ASPECT_RATIO") or DEFAULT_OPENROUTER_IMAGE_ASPECT_RATIO).strip() or DEFAULT_OPENROUTER_IMAGE_ASPECT_RATIO
    output_format = (os.getenv("OPENROUTER_IMAGE_OUTPUT_FORMAT") or DEFAULT_OPENROUTER_IMAGE_OUTPUT_FORMAT).strip().lower() or DEFAULT_OPENROUTER_IMAGE_OUTPUT_FORMAT
    try:
        timeout_sec = int(os.getenv("OPENROUTER_TIMEOUT_SECONDS") or DEFAULT_OPENROUTER_TIMEOUT_SECONDS)
    except ValueError:
        timeout_sec = DEFAULT_OPENROUTER_TIMEOUT_SECONDS
    timeout_sec = max(10, min(timeout_sec, 300))
    try:
        download_timeout_sec = int(os.getenv("OPENROUTER_DOWNLOAD_TIMEOUT_SECONDS") or DEFAULT_OPENROUTER_DOWNLOAD_TIMEOUT_SECONDS)
    except ValueError:
        download_timeout_sec = DEFAULT_OPENROUTER_DOWNLOAD_TIMEOUT_SECONDS
    download_timeout_sec = max(10, min(download_timeout_sec, 120))
    return {
        "resolution": resolution,
        "aspect_ratio": aspect_ratio,
        "output_format": output_format,
        "timeout_sec": timeout_sec,
        "download_timeout_sec": download_timeout_sec,
    }


# Load environment at import time so module-level readers see configured values.
load_env()
