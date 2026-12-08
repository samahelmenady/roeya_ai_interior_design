"""Build comparison_sheet.png and verify output dimensions using system Python Pillow."""

from __future__ import annotations

import json
import os
from PIL import Image, ImageDraw, ImageFont, ImageOps

OUT_DIR = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    with open(os.path.join(OUT_DIR, "results.json"), "r", encoding="utf-8") as f:
        results = json.load(f)

    for rec in results:
        out_file = rec.get("output_file")
        if out_file:
            p = os.path.join(OUT_DIR, out_file)
            if os.path.exists(p):
                im = Image.open(p)
                rec["output_dimensions"] = f"{im.width}x{im.height}"

    with open(os.path.join(OUT_DIR, "results.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    with open(os.path.join(OUT_DIR, "comparison_entries.json"), "r", encoding="utf-8") as f:
        entries = json.load(f)

    tile_w, tile_h = 512, 512
    header_h = 74
    pad = 20
    cols = len(entries)
    canvas_w = pad + cols * (tile_w + pad)
    canvas_h = header_h + tile_h + 2 * pad

    canvas = Image.new("RGB", (canvas_w, canvas_h), (245, 244, 240))
    draw = ImageDraw.Draw(canvas)

    try:
        font_title = ImageFont.truetype("arial.ttf", 22)
        font_sub = ImageFont.truetype("arial.ttf", 16)
    except Exception:
        font_title = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    for idx, item in enumerate(entries):
        x = pad + idx * (tile_w + pad)
        y_img = header_h + pad

        path = item.get("path")
        subtitle = item["subtitle"]
        if path and os.path.exists(path):
            im = Image.open(path).convert("RGB")
            if idx >= 2:
                # Replace mime with exact dimensions in subtitle
                parts = subtitle.split("|")
                subtitle = f"{parts[0].strip()} | {im.width}x{im.height}"
            im_fit = ImageOps.fit(im, (tile_w, tile_h), method=Image.Resampling.LANCZOS)
            canvas.paste(im_fit, (x, y_img))
        else:
            draw.rectangle([x, y_img, x + tile_w, y_img + tile_h], fill=(225, 210, 210), outline=(180, 60, 60), width=3)
            draw.text((x + 20, y_img + tile_h // 2 - 10), "FAILED / NO IMAGE", fill=(160, 30, 30), font=font_title)

        draw.text((x, pad), item["title"], fill=(25, 28, 35), font=font_title)
        draw.text((x, pad + 30), subtitle, fill=(85, 90, 100), font=font_sub)

    out_path = os.path.join(OUT_DIR, "comparison_sheet.png")
    canvas.save(out_path, format="PNG")
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()
