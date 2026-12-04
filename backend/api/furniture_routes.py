"""Flask Blueprint for Furniture Price Prediction, Recommendation & Local Image Serving."""

from __future__ import annotations

import os
from flask import Blueprint, abort, jsonify, request, send_from_directory

from backend.features.furniture.catalog_service import get_categories, get_filters
from backend.features.furniture.prediction_service import predict_furniture_price
from backend.features.furniture.recommendation_service import IMAGES_ROOT, recommend_furniture
from backend.features.furniture.translations import (
    translate_category,
    translate_filters_payload,
    translate_recommendations_payload,
)

furniture_bp = Blueprint("furniture", __name__, url_prefix="/furniture")

ALLOWED_IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp")


@furniture_bp.get("/categories")
def furniture_categories():
    """Return the 12 furniture & decor categories with product counts."""
    try:
        cats = [
            {**c, "name_ar": translate_category(c["id"], c["name"])}
            for c in get_categories()
        ]
        return jsonify({"categories": cats}), 200
    except Exception as exc:
        return jsonify({"error": "Failed to load categories.", "details": str(exc)}), 500


@furniture_bp.get("/filters")
def furniture_filters():
    """Return dynamic filters for a selected category, optional subcategory & furniture_type."""
    category_id = request.args.get("category", "").strip()
    subcategory = request.args.get("subcategory", "").strip() or None
    furniture_type = request.args.get("furniture_type", "").strip() or None
    if not category_id:
        return jsonify({"error": "Query parameter 'category' is required."}), 400

    try:
        data = get_filters(category_id, subcategory, furniture_type)
        return jsonify(translate_filters_payload(data)), 200
    except ValueError as val_exc:
        return jsonify({"error": str(val_exc)}), 400
    except Exception as exc:
        return jsonify({"error": "Failed to load filters.", "details": str(exc)}), 500


@furniture_bp.post("/predict")
def furniture_predict():
    """Predict furniture price in EGP from UI specifications."""
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON."}), 400

    payload = request.get_json(silent=True) or {}
    try:
        result = predict_furniture_price(payload)
        return jsonify(result), 200
    except ValueError as val_exc:
        return jsonify({"error": str(val_exc)}), 400
    except Exception as exc:
        return jsonify({"error": "Prediction failed.", "details": str(exc)}), 500


@furniture_bp.post("/recommend")
def furniture_recommend():
    """Return top furniture recommendations."""
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON."}), 400

    payload = request.get_json(silent=True) or {}
    try:
        result = recommend_furniture(
            payload,
            limit=int(payload.get("limit", 4)),
            offset=int(payload.get("offset", 0)),
            sort_by=str(payload.get("sort_by", "match")),
        )
        return jsonify(translate_recommendations_payload(result)), 200
    except ValueError as val_exc:
        return jsonify({"error": str(val_exc)}), 400
    except Exception as exc:
        return jsonify({"error": "Recommendation failed.", "details": str(exc)}), 500


@furniture_bp.get("/images/<path:filename>")
def furniture_image(filename: str):
    """Serve local IKEA product images safely (restricted to images-us/*.jpg)."""
    norm = filename.replace("\\", "/").lstrip("/")
    if ".." in norm or not norm.startswith("images-us/") or not norm.lower().endswith(ALLOWED_IMAGE_EXTS):
        abort(404)
    full_path = os.path.abspath(os.path.join(IMAGES_ROOT, norm))
    if not full_path.startswith(os.path.abspath(IMAGES_ROOT)) or not os.path.isfile(full_path):
        abort(404)
    return send_from_directory(IMAGES_ROOT, norm, max_age=86400)
