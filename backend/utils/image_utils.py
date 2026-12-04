"""Shared image decoding, magic-byte validation, and MIME helpers."""

from __future__ import annotations

import base64
import logging
import re

from backend.core.exceptions import CfUnsupportedImageError

logger = logging.getLogger(__name__)

MAX_IMAGE_BYTES = 10 * 1024 * 1024  # 10 MB per image

ANALYSIS_ALLOWED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
    "image/gif",
    "image/heic",
    "image/heif",
}

CLOUDFLARE_SUPPORTED_MIME_TYPES = {
    "image/jpeg",
    "image/png",
    "image/webp",
    "image/gif",
}

MIME_NEEDS_CONVERSION = {"image/heic", "image/heif"}


def looks_like_image(data: bytes, mime_type: str) -> bool:
    """Quick magic-byte validation — rejects corrupt or placeholder payloads."""
    if len(data) < 4:
        return False
    if mime_type == "image/jpeg" and data[:2] == b"\xff\xd8":
        return True
    if mime_type == "image/png" and data[:8] == b"\x89PNG\r\n\x1a\n":
        return True
    if mime_type == "image/webp" and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return True
    if mime_type == "image/gif" and data[:6] in (b"GIF87a", b"GIF89a"):
        return True
    return False


def detect_image_mime(b64_str: str) -> str:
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


def ext_for_mime(mime_type: str) -> str:
    return {
        "image/jpeg": "jpg",
        "image/png": "png",
        "image/webp": "webp",
        "image/gif": "gif",
    }.get(mime_type, "jpg")


def decode_data_uri(
    data_uri: str,
    *,
    allowed_mimes: set[str] | None = None,
    check_magic: bool = False,
    reject_heic_for_cf: bool = False,
    label: str = "image",
) -> tuple[bytes | None, str | None]:
    """
    Decode a base64 data URI into (bytes, mime_type).
    Returns (None, None) on generic failure.
    Raises CfUnsupportedImageError when reject_heic_for_cf=True and MIME is HEIC/HEIF.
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

        if reject_heic_for_cf and mime_type in MIME_NEEDS_CONVERSION:
            raise CfUnsupportedImageError(
                f"{label}: Cloudflare Workers AI does not support {mime_type}.  "
                "Please convert the image to JPEG, PNG, WebP, or GIF before uploading."
            )

        if allowed_mimes is not None and mime_type not in allowed_mimes:
            logger.warning("%s: unsupported MIME type %s — skipping.", label, mime_type)
            return None, None

        image_bytes = base64.b64decode(encoded)
        if len(image_bytes) == 0:
            logger.warning("%s: decoded to zero bytes — skipping.", label)
            return None, None

        if len(image_bytes) > MAX_IMAGE_BYTES:
            logger.warning(
                "%s: decoded size %d bytes exceeds %d MB limit — skipping.",
                label,
                len(image_bytes),
                MAX_IMAGE_BYTES // (1024 * 1024),
            )
            return None, None

        if check_magic and not looks_like_image(image_bytes, mime_type):
            logger.warning("%s: magic-byte check failed — content may not be a valid image.", label)
            return None, None

        return image_bytes, mime_type
    except CfUnsupportedImageError:
        raise
    except Exception as exc:
        logger.warning("%s: failed to decode data URI — %s", label, exc)
        return None, None
