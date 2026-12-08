"""Flask Blueprint for Furniture Price Prediction, Recommendation & Local Image Serving."""

from __future__ import annotations

import os
from flask import Blueprint, abort, jsonify, request, send_from_directory

from backend.features.furniture.catalog_service import get_categories, get_filters, get_product_details
from backend.features.furniture.prediction_service import predict_furniture_price
from backend.features.furniture.recommendation_service import IMAGES_ROOT, recommend_furniture
from backend.features.furniture.translations import (
    translate_category,
    translate_filters_payload,
    translate_product_details_payload,
    translate_recommendations_payload,
)
from backend.features.furniture.visual_search_service import (
    NonFurnitureImageError,
    search_by_image,
)
from backend.utils.image_utils import MAX_IMAGE_BYTES, decode_data_uri

furniture_bp = Blueprint("furniture", __name__, url_prefix="/furniture")

ALLOWED_IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp")
ALLOWED_UPLOAD_MIMES = {"image/jpeg", "image/jpg", "image/png", "image/webp"}


def _parse_int_param(raw_val, name: str, default: int) -> int:
    if raw_val is None or raw_val == "":
        return default
    if isinstance(raw_val, bool):
        raise ValueError(f"Parameter '{name}' must be an integer.")
    try:
        return int(raw_val)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"Parameter '{name}' must be an integer.") from exc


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

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Request body must be a JSON object."}), 400
    try:
        result = predict_furniture_price(payload)
        return jsonify(result), 200
    except ValueError as val_exc:
        return jsonify({"error": str(val_exc)}), 400
    except FileNotFoundError as missing_exc:
        return jsonify({"error": "Price model or catalog data unavailable.", "details": str(missing_exc)}), 503
    except Exception as exc:
        return jsonify({"error": "Prediction failed.", "details": str(exc)}), 500


@furniture_bp.post("/recommend")
def furniture_recommend():
    """Return top furniture recommendations."""
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON."}), 400

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict):
        return jsonify({"error": "Request body must be a JSON object."}), 400
    try:
        limit = _parse_int_param(payload.get("limit"), "limit", 4)
        offset = _parse_int_param(payload.get("offset"), "offset", 0)
        result = recommend_furniture(
            payload,
            limit=limit,
            offset=offset,
            sort_by=str(payload.get("sort_by", "match")),
        )
        return jsonify(translate_recommendations_payload(result)), 200
    except ValueError as val_exc:
        return jsonify({"error": str(val_exc)}), 400
    except FileNotFoundError as missing_exc:
        return jsonify({"error": "Recommendation catalog or model unavailable.", "details": str(missing_exc)}), 503
    except Exception as exc:
        return jsonify({"error": "Recommendation failed.", "details": str(exc)}), 500


@furniture_bp.get("/products/<identifier>")
def furniture_product_detail(identifier: str):
    """Return full product details, variants, and gallery images for one product group."""
    try:
        detail = get_product_details(identifier)
        return jsonify(translate_product_details_payload(detail)), 200
    except KeyError as not_found_exc:
        return jsonify({"error": str(not_found_exc)}), 404
    except ValueError as val_exc:
        return jsonify({"error": str(val_exc)}), 400
    except Exception as exc:
        return jsonify({"error": "Failed to load product details.", "details": str(exc)}), 500


@furniture_bp.post("/visual-search")
def furniture_visual_search():
    """Classify an uploaded furniture image and return visually similar products."""
    image_bytes = b""
    limit = 6
    offset = 0
    selected_class = None

    try:
        if request.files and "image" in request.files:
            uploaded = request.files["image"]
            declared_mime = (uploaded.mimetype or "").split(";")[0].strip().lower()
            if declared_mime and declared_mime not in ("application/octet-stream",) and declared_mime not in ALLOWED_UPLOAD_MIMES:
                return jsonify({"error": "Unsupported file type. Please upload a JPG, PNG, or WebP image."}), 400
            image_bytes = uploaded.read(MAX_IMAGE_BYTES + 1)
            limit = _parse_int_param(request.form.get("limit"), "limit", 6)
            offset = _parse_int_param(request.form.get("offset"), "offset", 0)
            selected_class = (request.form.get("selected_class") or "").strip() or None
        elif request.is_json:
            payload = request.get_json(silent=True)
            if not isinstance(payload, dict):
                return jsonify({"error": "Request body must be a JSON object."}), 400
            raw_img = payload.get("image_data_uri") or payload.get("image") or ""
            if raw_img:
                decoded, mime = decode_data_uri(str(raw_img))
                if mime and mime.lower() not in ALLOWED_UPLOAD_MIMES:
                    return jsonify({"error": "Unsupported file type. Please upload a JPG, PNG, or WebP image."}), 400
                if decoded:
                    image_bytes = decoded
            limit = _parse_int_param(payload.get("limit"), "limit", 4)
            offset = _parse_int_param(payload.get("offset"), "offset", 0)
            selected_class = (payload.get("selected_class") or "").strip() or None
        else:
            return jsonify({"error": "Provide an image file ('image') or JSON 'image_data_uri'."}), 400
    except ValueError as param_exc:
        return jsonify({"error": str(param_exc)}), 400

    if not image_bytes:
        return jsonify({"error": "No valid image data provided."}), 400
    if len(image_bytes) > MAX_IMAGE_BYTES:
        return jsonify({"error": "Image file is too large (max 10 MB)."}), 400

    try:
        result = search_by_image(
            image_bytes,
            limit=limit,
            offset=offset,
            selected_class=selected_class,
        )
        return jsonify(translate_recommendations_payload(result)), 200
    except NonFurnitureImageError as nf_exc:
        return jsonify({
            "error": str(nf_exc),
            "error_ar": nf_exc.message_ar,
            "is_non_furniture": True,
            "predicted_class": nf_exc.predicted_class,
            "top_predictions": nf_exc.top_predictions,
        }), 422
    except ValueError as val_exc:
        return jsonify({"error": str(val_exc)}), 400
    except FileNotFoundError as missing_exc:
        return jsonify({"error": str(missing_exc)}), 503
    except Exception as exc:
        return jsonify({"error": "Visual search failed.", "details": str(exc)}), 500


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
