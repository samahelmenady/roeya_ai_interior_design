"""Intelligent Structured Prompt Builder for ROEYA interior design image generation."""

from __future__ import annotations

import re
from typing import Any

EXTENDED_ARABIC_TERMS: dict[str, str] = {
    "مستوحى من البحر": "inspired by the sea",
    "إضاءة للاسترخاء": "relaxing warm lighting",
    "إضاءة هادئة": "soft relaxing lighting",
    "إضاءة دافئة": "warm ambient lighting",
    "إضاءة مخفية": "hidden cove LED lighting",
    "غرفة معيشة": "living room",
    "غرفة نوم": "bedroom",
    "غرفة سفرة": "dining room",
    "مكتب": "office",
    "صالون": "living room",
    "مطبخ": "kitchen",
    "حمام": "bathroom",
    "أزرق": "blue", "ازرق": "blue",
    "أحمر": "red", "احمر": "red",
    "أبيض": "white", "ابيض": "white",
    "أسود": "black", "اسود": "black",
    "أخضر": "green", "اخضر": "green",
    "رمادي": "gray",
    "بيج": "beige",
    "خشب فاتح": "light wood",
    "خشب طبيعي": "natural wood",
    "خشب": "wood",
    "فاتح": "light",
    "داكن": "dark",
    "رخام": "marble",
    "زجاج": "glass",
    "سرير": "bed",
    "كرسي": "chair",
    "كنبة": "sofa",
    "طاولة": "table",
    "خزانة": "wardrobe",
    "لوحات": "wall art paintings",
    "نباتات": "indoor plants",
    "البحر": "sea",
    "فندق": "hotel",
    "فاخر": "luxury",
    "مودرن": "modern",
    "كلاسيك": "classic",
    "كلاسيكي": "traditional classic",
    "انتقالي": "transitional",
    "اسكندنافي": "scandinavian",
    "حديث": "modern",
    "ريفي": "rustic",
    "صناعي": "industrial",
    "ساحلي": "coastal",
    "معاصر": "contemporary",
    "متوسطي": "mediterranean",
    "بسيط": "minimalist",
    "هادئ": "calm",
    "دافئ": "warm",
    "واسع": "spacious",
    "بدون زحمة": "uncluttered clean layout",
}

ARABIC_DESIGN_TRANSLATIONS: dict[str, str] = {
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

QUALITY_TAIL = (
    "High-end architectural visualization, wide-angle interior photography, "
    "realistic proportions, balanced composition, professional lighting, "
    "no people, no text, no watermark."
)


def translate_arabic_terms(text: str, extra_dict: dict[str, str] | None = None) -> str:
    """Translate known Arabic interior design terms to English while preserving meaning."""
    if not text:
        return ""
    merged = dict(EXTENDED_ARABIC_TERMS)
    if extra_dict:
        merged.update(extra_dict)
    out = str(text)
    for ar, en in sorted(merged.items(), key=lambda x: len(x[0]), reverse=True):
        out = out.replace(ar, f" {en} ")
    return re.sub(r"\s+", " ", out).strip()


def _expand_hex_with_rgb(text: str) -> str:
    """Append RGB(r, g, b) next to any #RRGGBB hex code for clearer image-model adherence."""
    def _repl(match: re.Match) -> str:
        hx = match.group(0).upper()
        r, g, b = int(hx[1:3], 16), int(hx[3:5], 16), int(hx[5:7], 16)
        return f"{hx} (RGB {r},{g},{b})"

    return re.sub(r"#[0-9A-Fa-f]{6}\b", _repl, text or "")


def _flatten(val: Any) -> str:
    if val in (None, "", [], {}):
        return ""
    if isinstance(val, list):
        items = [_flatten(v) for v in val]
        return ", ".join(x for x in items if x)
    if isinstance(val, dict):
        parts = []
        for k, v in val.items():
            fv = _flatten(v)
            if fv:
                parts.append(f"{k}: {fv}")
        return ", ".join(parts)
    return str(val).strip()


def build_structured_image_prompt(
    concept: dict[str, Any],
    user_data: dict[str, Any],
    max_chars: int = 2000,
    extra_arabic_dict: dict[str, str] | None = None,
) -> str:
    """
    Build a dynamic, conflict-free architectural image generation prompt
    combining ALL user selections, explicit keep/avoid constraints, lighting,
    materials, dimensions, inspiration, and reference image slot instructions.
    """
    tr = lambda v: translate_arabic_terms(_flatten(v), extra_arabic_dict)

    # 1. Core subject & spatial context (explicit user choice > detected)
    space = tr(user_data.get("space_type") or user_data.get("business_type") or concept.get("space_type") or user_data.get("detected_room_type") or "interior space")
    tier = tr(user_data.get("property_tier"))
    raw_interior_style = str(user_data.get("interior_style") or "").strip()
    if raw_interior_style.lower() == "other":
        raw_interior_style = ""
    style = tr(user_data.get("custom_style") or raw_interior_style or concept.get("style_direction") or user_data.get("detected_style") or "contemporary")
    mood = tr(user_data.get("mood") or concept.get("mood") or user_data.get("style_mood"))

    header_parts = [f"Photorealistic interior design render of a {space}"]
    if tier:
        header_parts[0] = f"Photorealistic {tier} interior design render of a {space}"
    if style:
        header_parts.append(f"{style} style")
    if mood:
        header_parts.append(f"{mood} atmosphere")

    sections: list[str] = [", ".join(header_parts) + "."]

    # 2. Spatial dimensions, condition & included spaces
    spatial_bits = []
    area = tr(user_data.get("area") or user_data.get("area_range"))
    dims = tr(user_data.get("dimensions"))
    ceil = tr(user_data.get("ceiling_height"))
    spaces_inc = tr(user_data.get("included_spaces"))
    cond = tr(user_data.get("current_condition") or user_data.get("space_condition"))
    space_notes = tr(user_data.get("space_notes"))
    if area:
        spatial_bits.append(f"area {area}")
    if dims:
        spatial_bits.append(f"dimensions {dims}")
    if ceil:
        spatial_bits.append(f"ceiling height {ceil}")
    if spaces_inc:
        spatial_bits.append(f"including {spaces_inc}")
    if cond:
        spatial_bits.append(f"current state: {cond}")
    if space_notes:
        spatial_bits.append(f"architectural context: {space_notes}")
    if spatial_bits:
        sections.append("Space layout: " + ", ".join(spatial_bits) + ".")

    # 3. Colors & Brand Palette + Explicit Exclusions
    pref_colors = tr(user_data.get("preferred_colors") or concept.get("preferred_colors"))
    brand_colors = tr(user_data.get("brand_colors"))
    avoid_colors = tr(user_data.get("colors_to_avoid") or concept.get("colors_to_avoid"))
    style_palette = tr(user_data.get("style_palette"))
    palette_meta = user_data.get("color_palette_meta") if isinstance(user_data.get("color_palette_meta"), dict) else {}
    meta_hexes = palette_meta.get("colors") if isinstance(palette_meta.get("colors"), list) else []

    strict_color_spec = _expand_hex_with_rgb(pref_colors)
    if meta_hexes and not any(str(h).upper() in strict_color_spec.upper() for h in meta_hexes):
        expanded_meta = _expand_hex_with_rgb(", ".join(str(h) for h in meta_hexes))
        strict_color_spec = f"{strict_color_spec} ({expanded_meta})".strip() if strict_color_spec else expanded_meta

    color_line = []
    if strict_color_spec:
        color_line.append(
            f"STRICT MANDATORY color palette: {strict_color_spec} — distribute these exact hues and saturation "
            "harmoniously across walls, main furniture, upholstery fabrics, area rugs, and decorative accents, "
            "allowing only natural shading from lighting and materials"
        )
    elif style_palette:
        color_line.append(f"color palette inspired by {style_palette}")
    if brand_colors:
        color_line.append(f"brand accent colors: {_expand_hex_with_rgb(brand_colors)}")
    if color_line:
        sections.append("Colors: " + "; ".join(color_line) + ".")

    # 4. Materials & Furniture & Equipment
    mats = tr(user_data.get("materials") or concept.get("materials") or user_data.get("style_materials"))
    if mats:
        sections.append(f"Materials & finishes: {mats}.")

    furn = tr(user_data.get("furniture_requirements"))
    furn_other = tr(user_data.get("furniture_other"))
    equip_other = tr(user_data.get("equipment_other"))
    concept_furn = tr(concept.get("furniture_suggestions"))
    furn_bits = [x for x in (furn, furn_other, equip_other, concept_furn) if x]
    if furn_bits:
        sections.append("Furniture & fixtures: " + "; ".join(dict.fromkeys(furn_bits)) + ".")

    # 5. Lighting preferences
    lighting_obj = user_data.get("lighting") if isinstance(user_data.get("lighting"), dict) else {}
    light_bits = []
    if lighting_obj:
        if lighting_obj.get("temperature"):
            light_bits.append(f"{tr(lighting_obj['temperature'])} color temperature")
        if lighting_obj.get("purpose"):
            light_bits.append(f"for {tr(lighting_obj['purpose'])}")
        if lighting_obj.get("natural_light"):
            light_bits.append(f"natural light: {tr(lighting_obj['natural_light'])}")
        if lighting_obj.get("fixtures"):
            light_bits.append(f"fixtures: {tr(lighting_obj['fixtures'])}")
    if user_data.get("fixtures_other"):
        light_bits.append(tr(user_data["fixtures_other"]))
    if not light_bits and concept.get("lighting_suggestions"):
        light_bits.append(tr(concept.get("lighting_suggestions")))
    if light_bits:
        sections.append("Lighting: " + ", ".join(light_bits) + ".")

    # 6. Personal Inspiration & Additional User Instructions
    insp = tr(user_data.get("personal_inspiration"))
    add_prefs = tr(user_data.get("additional_prefs"))
    if insp:
        sections.append(f"Design inspiration: {insp}.")
    if add_prefs:
        sections.append(f"Additional requirements: {add_prefs}.")

    # 7. Enrich with Gemini's visual scene prompt if available (without overriding user constraints)
    gemini_prompt = tr(concept.get("image_generation_prompt"))
    if gemini_prompt and len(gemini_prompt) > 30:
        sections.append(f"Scene details: {gemini_prompt}")

    # 8. Protected Suffix: Strict Color Constraint + Avoid constraints + Reference image slot roles + Quality tail
    protected_parts: list[str] = []
    if strict_color_spec:
        protected_parts.append(
            f"Mandatory exact colors: {strict_color_spec}; do not substitute unrelated dominant colors."
        )
    if avoid_colors:
        protected_parts.append(f"Strictly avoid colors: {avoid_colors}.")

    uploads = user_data.get("uploads") if isinstance(user_data.get("uploads"), dict) else {}
    has_space = bool((uploads.get("spacePhoto") or uploads.get("space_photo") or "").startswith("data:"))
    has_logo = bool((uploads.get("brandLogo") or uploads.get("brand_logo") or "").startswith("data:"))
    has_palette_img = bool(palette_meta.get("image"))

    if has_space:
        protected_parts.append(
            "Image 0 is the existing space — preserve the camera viewpoint, room proportions, windows, and doors while applying the requested style."
        )
    if has_logo:
        slot = 1 if has_space else 0
        protected_parts.append(
            f"Image {slot} is the brand logo — use its colors and shapes as subtle accent references, not as a dominant visual element."
        )
    if has_palette_img:
        palette_slot = (1 if has_space else 0) + (1 if has_logo else 0)
        protected_parts.append(
            f"Image {palette_slot} is the strict color palette reference — match its exact hues, tones, and saturation across walls, furniture, fabrics, rugs, and decor without altering room geometry."
        )

    base_text = " ".join(sections).strip()
    if "architectural visualization" not in base_text.lower():
        protected_parts.append(QUALITY_TAIL)
    elif "no people" not in base_text.lower():
        protected_parts.append("no people, no text, no watermark.")
    protected_suffix = "  " + "  ".join(protected_parts) if protected_parts else ""
    max_base = max_chars - len(protected_suffix)
    if max_base < 120:
        protected_suffix = protected_suffix[: max_chars - 200]
        max_base = 200

    if len(base_text) > max_base:
        trimmed = base_text[:max_base]
        last_period = trimmed.rfind(".")
        base_text = trimmed[: last_period + 1] if last_period > max_base * 0.5 else trimmed.rstrip(", ").rstrip() + "."

    return (base_text + protected_suffix).strip()


def validate_prompt(prompt: str, width: int = 1024, height: int = 1024) -> None:
    """Validate prompt and output dimensions against Cloudflare FLUX.2 constraints."""
    if not prompt or len(prompt.strip()) < 20:
        raise ValueError("Generated image prompt is empty or too short.")
    if len(prompt) > 2000:
        raise ValueError(f"Prompt exceeds 2000 chars ({len(prompt)}).")
    for name, val in (("width", width), ("height", height)):
        if not (256 <= val <= 2048 and val % 8 == 0):
            raise ValueError(f"{name} must be a multiple of 8 in [256, 2048], got {val}.")
