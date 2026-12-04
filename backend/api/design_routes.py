"""Interior design generation API routes."""

from __future__ import annotations

import logging
from flask import Blueprint, jsonify, request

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
