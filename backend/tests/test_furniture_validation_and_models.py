"""Comprehensive STEP 3 backend validation, image upload, failure, and exchange-rate tests."""

from __future__ import annotations

import base64
import io
import json
import os
import unittest
from unittest.mock import patch

import numpy as np
from PIL import Image

from backend.app import app
from backend.core.config import DATA_IKEA_DIR, ROOT_DIR
from backend.features.furniture.catalog_service import get_categories, load_full_catalog
from backend.features.furniture.prediction_service import (
    get_exchange_rate_info,
    load_price_model,
)
from backend.utils.image_utils import MAX_IMAGE_BYTES


def _load_real_sofa_image() -> Image.Image:
    full_df = load_full_catalog()
    sofa_row = full_df[full_df["ui_category_id"] == "sofas_armchairs"].iloc[0]
    img_rel = str(sofa_row["primary_image"]).lstrip("/")
    img_path = os.path.join(DATA_IKEA_DIR, "images", img_rel)
    with Image.open(img_path) as im:
        return im.convert("RGB")


def _encode_pil(im: Image.Image, fmt: str) -> bytes:
    buf = io.BytesIO()
    im.save(buf, format=fmt)
    return buf.getvalue()


class FurnitureValidationAndUploadTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = app.test_client()
        load_price_model()
        cls.real_sofa_img = _load_real_sofa_image()

    # ── 1. Exchange rate source verification ──
    def test_exchange_rate_loaded_from_processed_json(self):
        fx_path = os.path.join(ROOT_DIR, "data", "processed", "exchange_rates.json")
        with open(fx_path, "r", encoding="utf-8") as fh:
            fx_json = json.load(fh)
        expected_rate = float(fx_json["rates_to_egp"]["USD"])

        info = get_exchange_rate_info()
        self.assertEqual(info["rate"], expected_rate)
        self.assertEqual(info["date"], fx_json["date"])
        self.assertEqual(info["source"], fx_json["source"])

        resp = self.client.post("/furniture/predict", json={"category": "sofas_armchairs"})
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data["exchange_rate_usd_to_egp"], expected_rate)
        self.assertIn(f"1 USD = {expected_rate:.2f} EGP", data["price_note"])
        self.assertEqual(data["exchange_rate_date"], fx_json["date"])

    # ── 2. Predict & Recommend validation edge cases ──
    def test_predict_all_12_categories_valid(self):
        for cat in get_categories():
            resp = self.client.post("/furniture/predict", json={"category": cat["id"]})
            self.assertEqual(resp.status_code, 200, msg=f"Failed for {cat['id']}")
            body = resp.get_json()
            self.assertEqual(body["currency"], "EGP")
            self.assertGreater(body["predicted_price_egp"], 0)

    def test_predict_rejects_bad_payload_types_missing_and_invalid_bounds(self):
        # Missing JSON header or non-dict JSON
        self.assertEqual(self.client.post("/furniture/predict", data="plain").status_code, 400)
        self.assertEqual(self.client.post("/furniture/predict", json=["sofas_armchairs"]).status_code, 400)

        bad_payloads = [
            {},
            {"category": "does_not_exist"},
            {"category": 123},
            {"category": "sofas_armchairs", "width": 0},
            {"category": "sofas_armchairs", "width": -15},
            {"category": "sofas_armchairs", "depth": 1000.5},
            {"category": "sofas_armchairs", "height": 9999999},
            {"category": "sofas_armchairs", "width": "abc"},
            {"category": "sofas_armchairs", "width": True},
            {"category": "sofas_armchairs", "n_seats": -1},
            {"category": "sofas_armchairs", "n_seats": 101},
            {"category": "sofas_armchairs", "n_drawers": 2.5},
            {"category": "sofas_armchairs", "n_pieces": False},
        ]
        for p in bad_payloads:
            resp = self.client.post("/furniture/predict", json=p)
            self.assertEqual(resp.status_code, 400, msg=f"Expected 400 for payload {p}, got {resp.status_code}")

    def test_recommend_rejects_bad_dimensions_counts_price_and_pagination(self):
        bad_payloads = [
            {},
            {"category": "bad_cat"},
            {"category": "sofas_armchairs", "width": -5},
            {"category": "sofas_armchairs", "width": 5000},
            {"category": "sofas_armchairs", "depth": "not_a_number"},
            {"category": "sofas_armchairs", "n_seats": 500},
            {"category": "sofas_armchairs", "predicted_price_egp": -100},
            {"category": "sofas_armchairs", "predicted_price_egp": True},
            {"category": "sofas_armchairs", "limit": "six"},
            {"category": "sofas_armchairs", "offset": "zero"},
        ]
        for p in bad_payloads:
            resp = self.client.post("/furniture/recommend", json=p)
            self.assertEqual(resp.status_code, 400, msg=f"Expected 400 for recommend payload {p}")

    def test_recommend_limit_6_real_products_only(self):
        resp = self.client.post("/furniture/recommend", json={
            "category": "sofas_armchairs",
            "limit": 6,
            "offset": 0,
        })
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(len(data["recommendations"]), 6)

    def test_filters_missing_or_invalid_category(self):
        self.assertEqual(self.client.get("/furniture/filters").status_code, 400)
        self.assertEqual(self.client.get("/furniture/filters?category=bad").status_code, 400)

    # ── 3. Server & model failure responses ──
    def test_predict_handles_model_missing_and_crash(self):
        with patch("backend.features.furniture.prediction_service.load_price_model", side_effect=FileNotFoundError("missing model")):
            resp = self.client.post("/furniture/predict", json={"category": "sofas_armchairs"})
            self.assertEqual(resp.status_code, 503)

        with patch("backend.features.furniture.prediction_service.load_price_model", side_effect=RuntimeError("boom")):
            resp = self.client.post("/furniture/predict", json={"category": "sofas_armchairs"})
            self.assertEqual(resp.status_code, 500)

    def test_visual_search_handles_model_missing_and_crash(self):
        jpg_bytes = _encode_pil(self.real_sofa_img, "JPEG")
        with patch("backend.api.furniture_routes.search_by_image", side_effect=FileNotFoundError("missing dl model")):
            resp = self.client.post(
                "/furniture/visual-search",
                data={"image": (io.BytesIO(jpg_bytes), "sofa.jpg")},
                content_type="multipart/form-data",
            )
            self.assertEqual(resp.status_code, 503)

        with patch("backend.api.furniture_routes.search_by_image", side_effect=RuntimeError("dl crash")):
            resp = self.client.post(
                "/furniture/visual-search",
                data={"image": (io.BytesIO(jpg_bytes), "sofa.jpg")},
                content_type="multipart/form-data",
            )
            self.assertEqual(resp.status_code, 500)

    # ── 4. Visual Search Upload Format, Size, Corruption & Non-Furniture Validation ──
    def test_visual_search_accepts_jpg_png_webp(self):
        for fmt, ext, mime in [
            ("JPEG", "jpg", "image/jpeg"),
            ("PNG", "png", "image/png"),
            ("WEBP", "webp", "image/webp"),
        ]:
            img_bytes = _encode_pil(self.real_sofa_img, fmt)
            resp = self.client.post(
                "/furniture/visual-search",
                data={"image": (io.BytesIO(img_bytes), f"sofa.{ext}", mime), "limit": "6"},
                content_type="multipart/form-data",
            )
            self.assertEqual(resp.status_code, 200, msg=f"Format {fmt} failed: {resp.get_json()}")
            data = resp.get_json()
            self.assertEqual(data["predicted_class"]["class_id"], "sofas_armchairs")
            self.assertLessEqual(len(data["recommendations"]), 6)
            self.assertGreater(len(data["recommendations"]), 0)

    def test_visual_search_rejects_oversized_file_over_10mb(self):
        huge_bytes = b"\xff\xd8\xff" + (b"0" * (MAX_IMAGE_BYTES + 128))
        resp = self.client.post(
            "/furniture/visual-search",
            data={"image": (io.BytesIO(huge_bytes), "huge.jpg", "image/jpeg")},
            content_type="multipart/form-data",
        )
        self.assertEqual(resp.status_code, 400)
        self.assertIn("10 MB", resp.get_json()["error"])

        b64_huge = "data:image/jpeg;base64," + base64.b64encode(huge_bytes).decode("ascii")
        resp_json = self.client.post("/furniture/visual-search", json={"image_data_uri": b64_huge})
        self.assertEqual(resp_json.status_code, 400)

    def test_visual_search_rejects_wrong_file_types_including_bmp_gif_and_spoofed_ext(self):
        bmp_bytes = _encode_pil(self.real_sofa_img, "BMP")
        gif_bytes = _encode_pil(self.real_sofa_img, "GIF")

        # BMP bytes uploaded even with .jpg filename (server inspects real PIL format!)
        r_bmp_spoof = self.client.post(
            "/furniture/visual-search",
            data={"image": (io.BytesIO(bmp_bytes), "spoofed.jpg", "image/jpeg")},
            content_type="multipart/form-data",
        )
        self.assertEqual(r_bmp_spoof.status_code, 400)

        # Declared BMP mimetype
        r_bmp_mime = self.client.post(
            "/furniture/visual-search",
            data={"image": (io.BytesIO(bmp_bytes), "sofa.bmp", "image/bmp")},
            content_type="multipart/form-data",
        )
        self.assertEqual(r_bmp_mime.status_code, 400)

        # GIF JSON data URI rejected on server
        gif_uri = "data:image/gif;base64," + base64.b64encode(gif_bytes).decode("ascii")
        self.assertEqual(self.client.post("/furniture/visual-search", json={"image_data_uri": gif_uri}).status_code, 400)

        # Plain text spoofed as .jpg
        r_txt = self.client.post(
            "/furniture/visual-search",
            data={"image": (io.BytesIO(b"hello this is plain text"), "fake.jpg", "image/jpeg")},
            content_type="multipart/form-data",
        )
        self.assertEqual(r_txt.status_code, 400)

    def test_visual_search_rejects_corrupted_image_bytes(self):
        # Valid JPEG header truncated halfway
        jpg_bytes = _encode_pil(self.real_sofa_img, "JPEG")
        corrupt_jpg = jpg_bytes[: max(12, len(jpg_bytes) // 8)]
        r_corrupt = self.client.post(
            "/furniture/visual-search",
            data={"image": (io.BytesIO(corrupt_jpg), "corrupt.jpg", "image/jpeg")},
            content_type="multipart/form-data",
        )
        self.assertEqual(r_corrupt.status_code, 400)

    def test_visual_search_rejects_non_furniture_images(self):
        # Blank white, solid blue, and random static noise should be flagged & rejected (422)
        non_furniture_imgs = [
            Image.new("RGB", (200, 200), (245, 245, 245)),
            Image.new("RGB", (200, 200), (25, 110, 210)),
            Image.fromarray(np.random.RandomState(42).randint(0, 256, (200, 200, 3), dtype=np.uint8)),
        ]
        for idx, im in enumerate(non_furniture_imgs):
            png_bytes = _encode_pil(im, "PNG")
            resp = self.client.post(
                "/furniture/visual-search",
                data={"image": (io.BytesIO(png_bytes), f"non_furniture_{idx}.png", "image/png")},
                content_type="multipart/form-data",
            )
            self.assertEqual(resp.status_code, 422, msg=f"Non-furniture test {idx} returned {resp.status_code}: {resp.get_json()}")
            body = resp.get_json()
            self.assertTrue(body.get("is_non_furniture"))

    def test_visual_search_rejects_invalid_limit_or_offset(self):
        jpg_bytes = _encode_pil(self.real_sofa_img, "JPEG")
        resp = self.client.post(
            "/furniture/visual-search",
            data={"image": (io.BytesIO(jpg_bytes), "sofa.jpg"), "limit": "abc"},
            content_type="multipart/form-data",
        )
        self.assertEqual(resp.status_code, 400)


if __name__ == "__main__":
    unittest.main()
