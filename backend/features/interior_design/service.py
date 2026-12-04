"""Orchestrates the 3-stage interior design pipeline (analysis -> concept -> image)."""

from __future__ import annotations

import logging
import time

from backend.features.interior_design.concept_service import (
    build_fallback_design_concept,
    generate_design_concept,
    normalize_user_payload,
    sanitize_payload,
)
from backend.features.interior_design.image_analysis import analyze_uploaded_images
from backend.features.interior_design.image_generation import generate_design_image
from backend.features.interior_design.schema import (
    normalize_extended_fields,
    resolve_preference_conflicts,
    validate_design_request,
)

logger = logging.getLogger(__name__)


class DesignValidationError(ValueError):
    """Raised when the design request payload is missing required fields."""

    def __init__(self, details: list[str]):
        super().__init__("Missing required fields.")
        self.details = details


def generate_interior_design(raw_payload: dict) -> dict:
    """Execute validation, image analysis, concept generation, and image rendering."""
    payload = sanitize_payload(raw_payload or {})
    user_data = normalize_extended_fields(normalize_user_payload(payload))
    user_data, conflict_notes = resolve_preference_conflicts(user_data)
    errors = validate_design_request(user_data)
    if errors:
        raise DesignValidationError(errors)

    t_start = time.time()

    # Stage 1: Image analysis (non-fatal)
    if isinstance(user_data.get("uploads"), dict):
        logger.info("[Stage 1/3] Image analysis — start.")
        t_img = time.time()
        try:
            enrichment = analyze_uploaded_images(user_data)
            if enrichment:
                logger.info(
                    "[Stage 1/3] Image analysis complete (%.1fs) — fields: %s",
                    time.time() - t_img,
                    list(enrichment.keys()),
                )
                user_data = {**user_data, **enrichment}
                if enrichment.get("detected_style") and not user_data.get("interior_style"):
                    user_data["interior_style"] = enrichment["detected_style"]
            else:
                logger.info(
                    "[Stage 1/3] Image analysis returned no enrichment (%.1fs).",
                    time.time() - t_img,
                )
        except Exception as analysis_exc:
            logger.warning(
                "[Stage 1/3] Image analysis skipped (%.1fs): %s",
                time.time() - t_img,
                analysis_exc,
            )
    else:
        logger.info("[Stage 1/3] No uploads — skipping image analysis.")

    # Stage 2: Concept generation (with fallback)
    logger.info("[Stage 2/3] Gemini concept generation — start.")
    t_concept = time.time()
    try:
        concept = generate_design_concept(user_data)
    except RuntimeError as key_exc:
        logger.warning(
            "[Stage 2/3] GEMINI_API_KEY not configured (%.1fs) — using fallback: %s",
            time.time() - t_concept,
            key_exc,
        )
        concept = build_fallback_design_concept(
            user_data,
            gemini_error={"error_type": "gemini_key_missing", "details": str(key_exc)},
        )

    logger.info(
        "[Stage 2/3] Concept generation complete (%.1fs) — error_type=%s",
        time.time() - t_concept,
        concept.get("error_type"),
    )
    error_type = concept.get("error_type")
    if error_type in {"gemini_unavailable", "gemini_invalid_json"}:
        logger.warning(
            "[Stage 2/3] Gemini failed (%s), using fallback. Details: %s",
            error_type,
            concept.get("details"),
        )
        concept = build_fallback_design_concept(user_data, gemini_error=concept)

    # Stage 3: Image generation
    logger.info("[Stage 3/3] Image generation — start.")
    t_img_gen = time.time()
    image_result = generate_design_image(concept, user_data)
    logger.info(
        "[Stage 3/3] Image generation complete (%.1fs) — status=%s provider=%s",
        time.time() - t_img_gen,
        image_result.get("image_generation_status"),
        image_result.get("image_provider"),
    )
    concept.update(image_result)

    concept_ok = bool(concept.get("design_brief") or concept.get("concept_summary"))
    image_ok = image_result.get("image_generation_status") == "success"
    concept["success"] = concept_ok and image_ok
    concept["concept_generation_ok"] = concept_ok
    concept["image_generation_ok"] = image_ok
    concept["conflict_resolutions"] = conflict_notes

    logger.info(
        "Total request time: %.1fs — concept_ok=%s image_ok=%s",
        time.time() - t_start,
        concept_ok,
        image_ok,
    )
    return concept
