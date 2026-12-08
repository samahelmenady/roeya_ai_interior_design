"""Isolated Benchmark for ROEYA Image Generation Models on Cloudflare Workers AI.

Does NOT modify any core project files. Imports existing prompt/schema helpers
to ensure the exact same dynamic prompt and reference images are sent to:
  1. @cf/black-forest-labs/flux-2-klein-4b
  2. @cf/black-forest-labs/flux-2-klein-9b
  3. @cf/black-forest-labs/flux-2-dev (20 steps)
"""

from __future__ import annotations

import base64
import json
import os
import shutil
import sys
import time
import requests

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from backend.core.config import get_cloudflare_raw_config
from backend.features.interior_design.concept_service import (
    build_fallback_design_concept,
    generate_design_concept,
    normalize_user_payload,
    sanitize_payload,
)
from backend.features.interior_design.image_analysis import analyze_uploaded_images
from backend.features.interior_design.prompt_builder import (
    ARABIC_DESIGN_TRANSLATIONS,
    build_structured_image_prompt,
    validate_prompt,
)
from backend.features.interior_design.schema import (
    normalize_extended_fields,
    resolve_preference_conflicts,
)
from backend.utils.image_utils import detect_image_mime, ext_for_mime

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
SPACE_SRC = os.path.join(ROOT_DIR, "frontend", "assets", "upload_images", "space_photo.png")
STYLE_SRC = os.path.join(ROOT_DIR, "frontend", "assets", "upload_images", "style_reference.png")

MODELS_TO_TEST = [
    {
        "key": "flux_2_klein_4b",
        "label": "FLUX.2 Klein 4B",
        "model_id": "@cf/black-forest-labs/flux-2-klein-4b",
        "steps": None,
        "expected_neurons_note": "146.96 Neurons (flat: 4*26.05 out + 8*5.37 in) or ~588 Neurons if x4 steps",
    },
    {
        "key": "flux_2_klein_9b",
        "label": "FLUX.2 Klein 9B",
        "model_id": "@cf/black-forest-labs/flux-2-klein-9b",
        "steps": None,
        "expected_neurons_note": "~1,727.28 Neurons (1,363.64 first MP + 2*181.82 input MP)",
    },
    {
        "key": "flux_2_dev_20steps",
        "label": "FLUX.2 Dev (20 Steps)",
        "model_id": "@cf/black-forest-labs/flux-2-dev",
        "steps": 20,
        "expected_neurons_note": "~6,000 Neurons (4*20*37.50 out + 2*4*20*18.75 in)",
    },
]


def to_data_uri(path: str, mime: str = "image/png") -> str:
    with open(path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("utf-8")
    return f"data:{mime};base64,{b64}"


def build_benchmark_prompt() -> tuple[dict, dict, str]:
    space_uri = to_data_uri(SPACE_SRC, "image/png")
    style_uri = to_data_uri(STYLE_SRC, "image/png")

    raw_payload = {
        "projectType": "residential",
        "projectName": "ROEYA Benchmark Living Room",
        "spaceType": "living room",
        "interiorStyle": "Modern Luxury",
        "mood": "Calm and Warm",
        "preferredColors": ["warm beige", "deep navy blue", "cream", "natural walnut wood", "brushed brass"],
        "colorsToAvoid": ["red", "bright neon", "black walls"],
        "materials": ["boucle fabric", "travertine marble", "natural walnut wood", "brushed brass"],
        "furnitureRequirements": (
            "L-shaped cream boucle sectional sofa, round travertine coffee table, "
            "deep navy blue accent armchair, textured area rug, minimalist walnut TV console"
        ),
        "lighting": {
            "temperature": "warm",
            "purpose": "relaxing ambient and accent lighting",
            "natural_light": "abundant daylight through floor-to-ceiling windows",
            "fixtures": "recessed ceiling spotlights, hidden warm cove LED, arched brass floor lamp",
        },
        "additionalPrefs": (
            "Preserve the exact architectural geometry, slatted wood column on the left, "
            "back feature wall, and floor-to-ceiling black-framed windows on the right."
        ),
        "width": 1024,
        "height": 1024,
        "uploads": {
            "spacePhoto": space_uri,
            "styleReference": style_uri,
        },
    }

    payload = sanitize_payload(raw_payload)
    user_data = normalize_extended_fields(normalize_user_payload(payload))
    user_data, conflict_notes = resolve_preference_conflicts(user_data)

    # Stage 1: Gemini Vision analysis (non-fatal)
    try:
        enrichment = analyze_uploaded_images(user_data)
        if enrichment:
            user_data = {**user_data, **enrichment}
    except Exception as exc:
        print(f"[Stage 1] Skipped/failed: {exc}")

    # Stage 2: Gemini Concept (with fallback)
    try:
        concept = generate_design_concept(user_data)
        if concept.get("error_type") in {"gemini_unavailable", "gemini_invalid_json"}:
            concept = build_fallback_design_concept(user_data, gemini_error=concept)
    except Exception as exc:
        print(f"[Stage 2] Using fallback concept: {exc}")
        concept = build_fallback_design_concept(user_data)

    prompt = build_structured_image_prompt(
        concept,
        user_data,
        max_chars=2000,
        extra_arabic_dict=ARABIC_DESIGN_TRANSLATIONS,
    )
    validate_prompt(prompt, 1024, 1024)

    # Save clean metadata without base64 blobs
    clean_user_data = {k: v for k, v in user_data.items() if k != "uploads"}
    clean_user_data["conflict_notes"] = conflict_notes
    return clean_user_data, concept, prompt


def call_cloudflare_model(
    account_id: str,
    api_token: str,
    model_id: str,
    prompt: str,
    space_bytes: bytes,
    style_bytes: bytes,
    steps: int | None = None,
) -> dict:
    endpoint = f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/{model_id}"
    headers = {"Authorization": f"Bearer {api_token}"}

    form_fields = {
        "prompt": prompt,
        "width": "1024",
        "height": "1024",
    }
    if steps is not None:
        form_fields["steps"] = str(steps)

    multipart_files = [(k, (None, v)) for k, v in form_fields.items()]
    multipart_files.append(("input_image_0", ("space_photo.png", space_bytes, "image/png")))
    multipart_files.append(("input_image_1", ("style_reference.png", style_bytes, "image/png")))

    t0 = time.perf_counter()
    try:
        resp = requests.post(endpoint, headers=headers, files=multipart_files, timeout=(60, 180))
        elapsed = round(time.perf_counter() - t0, 2)
    except Exception as exc:
        elapsed = round(time.perf_counter() - t0, 2)
        return {
            "status": "request_exception",
            "http_status": None,
            "elapsed_sec": elapsed,
            "error": str(exc),
        }

    interesting_headers = {
        k: v for k, v in resp.headers.items()
        if any(tok in k.lower() for tok in ("rate", "limit", "neuron", "cf-ray", "cost", "usage", "retry"))
    }

    if not resp.ok:
        return {
            "status": "http_error",
            "http_status": resp.status_code,
            "elapsed_sec": elapsed,
            "headers": interesting_headers,
            "error": resp.text[:600],
        }

    try:
        body = resp.json()
    except Exception as exc:
        return {
            "status": "invalid_json",
            "http_status": resp.status_code,
            "elapsed_sec": elapsed,
            "headers": interesting_headers,
            "error": f"Non-JSON response: {exc}",
        }

    if not body.get("success"):
        return {
            "status": "api_success_false",
            "http_status": resp.status_code,
            "elapsed_sec": elapsed,
            "headers": interesting_headers,
            "error": json.dumps(body.get("errors") or body)[:500],
        }

    result_obj = body.get("result") or {}
    img_b64 = result_obj.get("image")
    if not img_b64:
        return {
            "status": "missing_image",
            "http_status": resp.status_code,
            "elapsed_sec": elapsed,
            "headers": interesting_headers,
            "error": f"Missing result.image; keys={list(result_obj.keys())}",
        }

    mime = detect_image_mime(img_b64)
    img_bytes = base64.b64decode(img_b64)
    return {
        "status": "success",
        "http_status": resp.status_code,
        "elapsed_sec": elapsed,
        "headers": interesting_headers,
        "mime": mime,
        "image_bytes": img_bytes,
        "result_keys": list(result_obj.keys()),
        "messages": body.get("messages"),
    }


def create_comparison_sheet(entries: list[dict], out_path: str) -> None:
    """Create a side-by-side comparison grid with Original, Style Ref, and the 3 outputs."""
    tile_w, tile_h = 512, 512
    header_h = 70
    pad = 20
    cols = len(entries)
    canvas_w = pad + cols * (tile_w + pad)
    canvas_h = header_h + tile_h + 2 * pad

    canvas = Image.new("RGB", (canvas_w, canvas_h), (245, 244, 240))
    draw = ImageDraw.Draw(canvas)

    try:
        font_title = ImageFont.truetype("arial.ttf", 20)
        font_sub = ImageFont.truetype("arial.ttf", 15)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    for idx, item in enumerate(entries):
        x = pad + idx * (tile_w + pad)
        y_img = header_h + pad

        draw.text((x, pad), item["title"], fill=(25, 28, 35), font=font_title)
        draw.text((x, pad + 28), item["subtitle"], fill=(90, 95, 105), font=font_sub)

        if item.get("path") and os.path.exists(item["path"]):
            im = Image.open(item["path"]).convert("RGB")
            im_fit = ImageOps.fit(im, (tile_w, tile_h), method=Image.Resampling.LANCZOS)
            canvas.paste(im_fit, (x, y_img))
        else:
            draw.rectangle([x, y_img, x + tile_w, y_img + tile_h], fill=(220, 210, 210), outline=(180, 60, 60), width=3)
            draw.text((x + 20, y_img + tile_h // 2 - 10), "FAILED / NO IMAGE", fill=(160, 30, 30), font=font_title)

    canvas.save(out_path, format="PNG")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copy2(SPACE_SRC, os.path.join(OUT_DIR, "00_original_space.png"))
    shutil.copy2(STYLE_SRC, os.path.join(OUT_DIR, "00_style_reference.png"))

    with open(SPACE_SRC, "rb") as f:
        space_bytes = f.read()
    with open(STYLE_SRC, "rb") as f:
        style_bytes = f.read()

    print("Building dynamic prompt using ROEYA pipeline...")
    clean_user_data, concept, prompt = build_benchmark_prompt()
    print(f"Prompt ready ({len(prompt)} chars).")

    with open(os.path.join(OUT_DIR, "prompt_and_config.json"), "w", encoding="utf-8") as f:
        json.dump(
            {
                "prompt": prompt,
                "prompt_length_chars": len(prompt),
                "resolution": "1024x1024",
                "user_data": clean_user_data,
                "concept": concept,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    account_id, api_token, _ = get_cloudflare_raw_config()
    results_summary = []
    comparison_entries = [
        {"title": "Original Space", "subtitle": "Input 0 (1024x768)", "path": os.path.join(OUT_DIR, "00_original_space.png")},
        {"title": "Style Reference", "subtitle": "Input 1 (Moodboard)", "path": os.path.join(OUT_DIR, "00_style_reference.png")},
    ]

    for spec in MODELS_TO_TEST:
        print(f"\nRunning {spec['label']} ({spec['model_id']})...")
        res = call_cloudflare_model(
            account_id=account_id,
            api_token=api_token,
            model_id=spec["model_id"],
            prompt=prompt,
            space_bytes=space_bytes,
            style_bytes=style_bytes,
            steps=spec["steps"],
        )

        record = {
            "key": spec["key"],
            "label": spec["label"],
            "model_id": spec["model_id"],
            "steps": spec["steps"],
            "expected_neurons": spec["expected_neurons_note"],
            "status": res["status"],
            "http_status": res.get("http_status"),
            "elapsed_sec": res.get("elapsed_sec"),
            "headers": res.get("headers"),
            "error": res.get("error"),
            "output_file": None,
        }

        if res["status"] == "success":
            ext = ext_for_mime(res["mime"])
            out_name = f"{spec['key']}.{ext}"
            out_path = os.path.join(OUT_DIR, out_name)
            with open(out_path, "wb") as f:
                f.write(res["image_bytes"])
            record["output_file"] = out_name
            record["output_bytes"] = len(res["image_bytes"])
            record["mime"] = res["mime"]
            print(f"  SUCCESS in {res['elapsed_sec']}s -> {out_name} ({len(res['image_bytes'])} bytes)")
            comparison_entries.append({
                "title": spec["label"],
                "subtitle": f"{res['elapsed_sec']}s | {res['mime']}",
                "path": out_path,
            })
        else:
            print(f"  FAILED ({res['status']}, HTTP {res.get('http_status')}) in {res['elapsed_sec']}s: {res.get('error')}")
            comparison_entries.append({
                "title": spec["label"],
                "subtitle": f"FAILED ({res.get('http_status')}) | {res['elapsed_sec']}s",
                "path": None,
            })

        results_summary.append(record)

    with open(os.path.join(OUT_DIR, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results_summary, f, ensure_ascii=False, indent=2)

    with open(os.path.join(OUT_DIR, "comparison_entries.json"), "w", encoding="utf-8") as f:
        json.dump(comparison_entries, f, ensure_ascii=False, indent=2)

    print("\nBenchmark API calls finished. Run make_sheet.py with system python to build comparison_sheet.png.")


if __name__ == "__main__":
    main()
