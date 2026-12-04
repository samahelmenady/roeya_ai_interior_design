"""Backend unit and API tests for Furniture Price Prediction, Recommendation & Images."""

import unittest

from backend.app import app
from backend.features.furniture.catalog_service import get_categories
from backend.features.furniture.prediction_service import load_price_model


class FurnitureMLTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = app.test_client()
        load_price_model()

    def test_existing_health_endpoint_intact(self):
        resp = self.client.get("/api/health")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.get_json(), {"status": "ok"})

    def test_get_categories_returns_12(self):
        resp = self.client.get("/furniture/categories")
        self.assertEqual(resp.status_code, 200)
        cats = resp.get_json()["categories"]
        self.assertEqual(len(cats), 12)
        for cat in cats:
            self.assertGreater(cat["product_count"], 0)

    def test_get_filters_all_12_categories(self):
        for cat in get_categories():
            resp = self.client.get(f"/furniture/filters?category={cat['id']}")
            self.assertEqual(resp.status_code, 200)
            data = resp.get_json()
            self.assertGreater(len(data["subcategories"]), 0)
            self.assertIn("relevant_fields", data)
            sub0 = data["subcategories"][0]
            resp_sub = self.client.get(
                "/furniture/filters",
                query_string={"category": cat["id"], "subcategory": sub0},
            )
            self.assertEqual(resp_sub.status_code, 200)
            self.assertGreater(resp_sub.get_json()["product_count"], 0)

    def test_filters_invalid_category_returns_400(self):
        resp = self.client.get("/furniture/filters?category=nonexistent")
        self.assertEqual(resp.status_code, 400)

    def test_predict_across_categories_and_partial_inputs(self):
        payloads = [
            {"category": "sofas_armchairs", "subcategory": "Sofas & sectionals", "furniture_type": "Three-seat sofas", "n_seats": 3, "upholstery_material": "polyester", "color": "beige", "width": 89, "depth": 37, "height": 32},
            {"category": "sofas_armchairs", "subcategory": "Sofas & sectionals"},
            {"category": "beds_mattresses", "subcategory": "Beds", "furniture_type": "Bed frames", "material": "Steel", "bed_size": "queen", "has_storage": True},
            {"category": "storage_organization", "subcategory": "Armoires & wardrobes", "material": "Particleboard", "n_doors": 2, "n_drawers": 3, "n_shelves": 4},
            {"category": "tables_chairs", "subcategory": "Dining furniture", "furniture_type": "Dining sets", "material": "Solid pine", "width": 55, "depth": 30},
            {"category": "lighting", "subcategory": "Lamps & light fixtures", "material": "Plastic", "width": 18},
        ]
        for p in payloads:
            resp = self.client.post("/furniture/predict", json=p)
            self.assertEqual(resp.status_code, 200)
            data = resp.get_json()
            self.assertGreaterEqual(data["predicted_price_egp"], 0.0)
            self.assertEqual(data["currency"], "EGP")

    def test_predict_invalid_inputs_return_400(self):
        self.assertEqual(self.client.post("/furniture/predict", json={}).status_code, 400)
        self.assertEqual(
            self.client.post("/furniture/predict", json={"category": "sofas_armchairs", "width": -5}).status_code,
            400,
        )

    def test_recommend_top5_unique_local_images_and_fallback(self):
        resp = self.client.post("/furniture/recommend", json={
            "category": "sofas_armchairs",
            "subcategory": "Sofas & sectionals",
            "furniture_type": "Three-seat sofas",
            "material": "Polyester",
            "n_seats": 3,
            "predicted_price_egp": 45000.0,
        })
        self.assertEqual(resp.status_code, 200)
        recs = resp.get_json()["recommendations"]
        self.assertEqual(len(recs), 4)
        ids = [r["product_id"] for r in recs]
        self.assertEqual(len(ids), len(set(ids)))
        for r in recs:
            self.assertTrue(r["image_url"].startswith("/furniture/images/images-us/"))
            self.assertTrue(r["product_url"].startswith("https://"))
            self.assertGreater(r["price_egp"], 0)
            self.assertGreater(r["price_usd"], 0)
            # Verify local image endpoint serves HTTP 200
            img_resp = self.client.get(r["image_url"])
            self.assertEqual(img_resp.status_code, 200)
            img_resp.close()

        # Fallback test on impossible color/material combo
        fb_resp = self.client.post("/furniture/recommend", json={
            "category": "lighting",
            "material": "Unobtainium",
            "color": "invisible-neon",
        })
        self.assertEqual(fb_resp.status_code, 200)
        fb_data = fb_resp.get_json()
        self.assertTrue(fb_data["fallback_used"])
        self.assertGreater(len(fb_data["recommendations"]), 0)

    def test_image_endpoint_blocks_traversal(self):
        self.assertEqual(self.client.get("/furniture/images/../app.py").status_code, 404)
        self.assertEqual(self.client.get("/furniture/images/../../.env").status_code, 404)
        self.assertEqual(self.client.get("/furniture/images/images-us/nonexistent_file.jpg").status_code, 404)


if __name__ == "__main__":
    unittest.main()
