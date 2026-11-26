import logging
import os
import time

from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_cors import CORS

# ── Load .env at app startup so os.getenv() works from module-level code ──────
_backend_env = os.path.join(os.path.dirname(__file__), ".env")
_root_env    = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
if os.path.exists(_root_env):
    load_dotenv(_root_env, override=False)
if os.path.exists(_backend_env):
    load_dotenv(_backend_env, override=True)
load_dotenv(override=False)

try:
    from gemini_service import (
        build_fallback_design_concept, generate_design_concept,
        normalize_user_payload, sanitize_payload
    )
    from image_prompt_service import generate_design_image
    from image_analysis_service import analyze_uploaded_images
except ImportError:
    from .gemini_service import (
        build_fallback_design_concept, generate_design_concept,
        normalize_user_payload, sanitize_payload
    )
    from .image_prompt_service import generate_design_image
    from .image_analysis_service import analyze_uploaded_images


FRONTEND_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend"))
app = Flask(__name__, static_folder=FRONTEND_DIR if os.path.exists(FRONTEND_DIR) else None, static_url_path="")
CORS(app)


@app.get("/")
def serve_index():
    if app.static_folder and os.path.exists(os.path.join(app.static_folder, "index.html")):
        return app.send_static_file("index.html")
    return jsonify({"status": "ok", "message": "ROEYA API is running"})


def _validate_payload(data):
    errors = []
    if not data.get("project_type"):
        errors.append("project_type is required.")
    if not data.get("project_name"):
        errors.append("project_name is required.")
    if not (data.get("space_type") or data.get("business_type")):
        errors.append("space_type or business_type is required.")

    return errors


@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


@app.post("/api/generate-design")
def generate_design():
    if not request.is_json:
        return jsonify({"error": "Request body must be JSON."}), 400

    payload = sanitize_payload(request.get_json(silent=True) or {})
    user_data = normalize_user_payload(payload)
    errors = _validate_payload(user_data)
    if errors:
        return jsonify({"error": "Missing required fields.", "details": errors}), 400

    try:
        t_start = time.time()

        # ── Stage 1: Image analysis ──────────────────────────────────────────
        # Analyse uploaded images and merge plain-text signals into user_data.
        # Raw base64 strings in user_data["uploads"] are stripped inside
        # generate_design_concept before the text prompt is built.
        if isinstance(user_data.get("uploads"), dict):
            app.logger.info("[Stage 1/3] Image analysis — start.")
            t_img = time.time()
            try:
                enrichment = analyze_uploaded_images(user_data)
                if enrichment:
                    app.logger.info(
                        "[Stage 1/3] Image analysis complete (%.1fs) — fields: %s",
                        time.time() - t_img,
                        list(enrichment.keys()),
                    )
                    user_data = {**user_data, **enrichment}
                    # Auto-inject detected style when user did not pick one explicitly.
                    if enrichment.get("detected_style") and not user_data.get("interior_style"):
                        user_data["interior_style"] = enrichment["detected_style"]
                else:
                    app.logger.info(
                        "[Stage 1/3] Image analysis returned no enrichment (%.1fs).",
                        time.time() - t_img,
                    )
            except Exception as analysis_exc:
                app.logger.warning(
                    "[Stage 1/3] Image analysis skipped (%.1fs): %s",
                    time.time() - t_img,
                    analysis_exc,
                )
        else:
            app.logger.info("[Stage 1/3] No uploads — skipping image analysis.")

        # ── Stage 2: Concept generation ──────────────────────────────────────
        app.logger.info("[Stage 2/3] Gemini concept generation — start.")
        t_concept = time.time()
        try:
            concept = generate_design_concept(user_data)
        except RuntimeError as key_exc:
            # Missing GEMINI_API_KEY: route straight to fallback rather than 502.
            app.logger.warning(
                "[Stage 2/3] GEMINI_API_KEY not configured (%.1fs) — using fallback: %s",
                time.time() - t_concept,
                key_exc,
            )
            concept = build_fallback_design_concept(
                user_data,
                gemini_error={"error_type": "gemini_key_missing", "details": str(key_exc)},
            )
        app.logger.info(
            "[Stage 2/3] Concept generation complete (%.1fs) — error_type=%s",
            time.time() - t_concept,
            concept.get("error_type"),
        )
        error_type = concept.get("error_type")

        if error_type in {"gemini_unavailable", "gemini_invalid_json"}:
            app.logger.warning(
                "[Stage 2/3] Gemini failed (%s), using fallback. Details: %s",
                error_type,
                concept.get("details"),
            )
            concept = build_fallback_design_concept(user_data, gemini_error=concept)

        # ── Stage 3: Image generation ─────────────────────────────────────────
        # Pass enriched user_data (with image analysis signals) to image generation
        # so the prompt benefits from detected style/palette/mood.
        app.logger.info("[Stage 3/3] Image generation — start.")
        t_img_gen = time.time()
        image_result = generate_design_image(concept, user_data)
        app.logger.info(
            "[Stage 3/3] Image generation complete (%.1fs) — status=%s provider=%s",
            time.time() - t_img_gen,
            image_result.get("image_generation_status"),
            image_result.get("image_provider"),
        )
        concept.update(image_result)

        # success = True only when BOTH concept and image succeeded.
        # Previously this only forced success=True from image status when
        # concept.success was already False, leaving success=True even when
        # the image failed — the frontend would see success=True with no image.
        concept_ok = bool(concept.get("design_brief") or concept.get("concept_summary"))
        image_ok   = image_result.get("image_generation_status") == "success"
        concept["success"] = concept_ok and image_ok
        concept["concept_generation_ok"] = concept_ok
        concept["image_generation_ok"]   = image_ok

        app.logger.info(
            "Total request time: %.1fs — concept_ok=%s image_ok=%s",
            time.time() - t_start,
            concept_ok,
            image_ok,
        )

        return jsonify(concept)
    except Exception as exc:
        app.logger.exception("Failed to generate design concept")
        return jsonify({
            "error": "Could not generate the design concept right now.",
            "details": str(exc),
        }), 502


if __name__ == "__main__":
    debug = os.getenv("FLASK_DEBUG", "0") == "1"
    host = os.getenv("FLASK_HOST", "0.0.0.0")
    port = int(os.getenv("PORT", os.getenv("FLASK_PORT", "5000")))
    app.run(host=host, port=port, debug=debug)
