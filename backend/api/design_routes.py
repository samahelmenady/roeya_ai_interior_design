"""Interior design generation API routes."""

from __future__ import annotations

import logging
from flask import Blueprint, jsonify, request

from backend.features.interior_design.concept_service import (
    normalize_user_payload,
    sanitize_payload,
)
from backend.features.interior_design.image_generation import generate_design_image
from backend.features.interior_design.schema import normalize_extended_fields
from backend.features.interior_design.service import (
    DesignValidationError,
    generate_interior_design,
)

logger = logging.getLogger(__name__)
design_bp = Blueprint("design", __name__)


@design_bp.post("/api/generate-design")
def generate_design():
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON."}), 400

    payload = request.get_json(silent=True) or {}
    try:
        result = generate_interior_design(payload)
        return jsonify(result)
    except DesignValidationError as val_exc:
        return jsonify({"error": str(val_exc), "details": val_exc.details}), 400
    except Exception as exc:
        logger.exception("Failed to generate design concept")
        return jsonify({
            "error": "Could not generate the design concept right now.",
            "details": str(exc),
        }), 502


@design_bp.post("/api/regenerate-image")
def regenerate_image_only():
    """Retry Stage 3 (image generation) using an existing design concept without re-running Gemini."""
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON."}), 400

    body = request.get_json(silent=True) or {}
    concept = body.get("concept")
    raw_user_data = body.get("user_data") or body.get("payload") or {}
    if not isinstance(concept, dict) or not isinstance(raw_user_data, dict):
        return jsonify({"error": "Both 'concept' and 'user_data' objects are required."}), 400

    try:
        user_data = normalize_extended_fields(normalize_user_payload(sanitize_payload(raw_user_data)))
        image_result = generate_design_image(concept, user_data)
        return jsonify(image_result)
    except Exception:
        logger.exception("Failed to regenerate design image")
        return jsonify({
            "image_generation_status": "failed",
            "image_provider": "openrouter",
            "image_base64": None,
            "image_mime_type": None,
            "image_url": None,
            "image_generation_error": "Could not regenerate image right now.",
            "error_type": "OPENROUTER_TRANSIENT",
        }), 502
