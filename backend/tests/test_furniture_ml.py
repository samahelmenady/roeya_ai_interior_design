"""Backend unit and API tests for Furniture Price Prediction, Recommendation & Images."""

import base64
import io
import os
import unittest

from backend.app import app
from backend.core.config import DATA_IKEA_DIR
from backend.features.furniture.catalog_service import get_categories, load_full_catalog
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

    def test_recommend_deduplicates_variants_across_all_categories(self):
        for cat in get_categories():
            resp = self.client.post("/furniture/recommend", json={
                "category": cat["id"],
                "limit": 10,
                "offset": 0,
            })
            self.assertEqual(resp.status_code, 200)
            recs = resp.get_json()["recommendations"]
            self.assertGreater(len(recs), 0)
            group_ids = [r["product_group_id"] for r in recs]
            self.assertEqual(
                len(group_ids),
                len(set(group_ids)),
                f"Duplicate product group found in category {cat['id']}: {group_ids}",
            )

    def test_product_details_endpoint_full_dataset_and_variant_isolation(self):
        full_df = load_full_catalog()
        self.assertEqual(len(full_df), 30418)

        # Multi-variant product (e.g. POÄNG rocking chair or BRIMNES)
        multi_row = full_df[full_df["variant_count"] > 1].iloc[0]
        pid = str(multi_row["product_id"])
        expected_gid = str(multi_row["product_group_id"])
        expected_count = int(multi_row["variant_count"])

        resp = self.client.get(f"/furniture/products/{pid}")
        self.assertEqual(resp.status_code, 200)
        data = resp.get_json()
        self.assertEqual(data["product_group_id"], expected_gid)
        self.assertEqual(data["selected_product_id"], pid)
        self.assertEqual(data["variant_count"], expected_count)
        self.assertEqual(len(data["variants"]), expected_count)
        self.assertGreaterEqual(len(data["images"]), 1)
        for v in data["variants"]:
            self.assertEqual(v["product_group_id"], expected_gid)
            self.assertTrue(v["image_url"].startswith("/furniture/images/images-us/"))

        # Lookup by product_group_id directly also works
        resp_grp = self.client.get(f"/furniture/products/{expected_gid}")
        self.assertEqual(resp_grp.status_code, 200)
        self.assertEqual(resp_grp.get_json()["product_group_id"], expected_gid)

        # Product outside the 12 UI categories is still accessible with all details
        non_ui_row = full_df[full_df["ui_category_id"].isna()].iloc[0]
        resp_non_ui = self.client.get(f"/furniture/products/{non_ui_row['product_id']}")
        self.assertEqual(resp_non_ui.status_code, 200)
        self.assertEqual(resp_non_ui.get_json()["selected_product_id"], str(non_ui_row["product_id"]))

        # Unknown product returns 404
        self.assertEqual(self.client.get("/furniture/products/9999999999").status_code, 404)

    def test_visual_search_multipart_and_json(self):
        full_df = load_full_catalog()
        sofa_row = full_df[full_df["ui_category_id"] == "sofas_armchairs"].iloc[0]
        img_rel = str(sofa_row["primary_image"]).lstrip("/")
        img_path = os.path.join(DATA_IKEA_DIR, "images", img_rel)
        with open(img_path, "rb") as fh:
            img_bytes = fh.read()

        # Multipart upload (page 1: 10 items)
        resp1 = self.client.post(
            "/furniture/visual-search",
            data={"image": (io.BytesIO(img_bytes), "sofa.jpg"), "limit": "10", "offset": "0"},
            content_type="multipart/form-data",
        )
        self.assertEqual(resp1.status_code, 200)
        d1 = resp1.get_json()
        self.assertIn("predicted_class", d1)
        self.assertTrue(d1["predicted_class"]["name_ar"])
        self.assertGreater(len(d1["top_predictions"]), 0)
        self.assertEqual(len(d1["recommendations"]), 10)
        gids1 = [r["product_group_id"] for r in d1["recommendations"]]
        self.assertEqual(len(gids1), len(set(gids1)))
        for r in d1["recommendations"]:
            self.assertTrue(r.get("category_ar"))
            self.assertTrue(r["image_url"].startswith("/furniture/images/images-us/"))

        # JSON base64 upload (page 2: 10 more items, zero overlap)
        b64_uri = "data:image/jpeg;base64," + base64.b64encode(img_bytes).decode("ascii")
        resp2 = self.client.post(
            "/furniture/visual-search",
            json={
                "image_data_uri": b64_uri,
                "limit": 10,
                "offset": 10,
                "selected_class": d1["predicted_class"]["class_id"],
            },
        )
        self.assertEqual(resp2.status_code, 200)
        d2 = resp2.get_json()
        self.assertEqual(len(d2["recommendations"]), 10)
        gids2 = [r["product_group_id"] for r in d2["recommendations"]]
        self.assertEqual(len(set(gids1) & set(gids2)), 0)

        # Invalid/empty requests return 400
        self.assertEqual(self.client.post("/furniture/visual-search", json={}).status_code, 400)
        self.assertEqual(
            self.client.post("/furniture/visual-search", json={"image_data_uri": "not-an-image"}).status_code,
            400,
        )


if __name__ == "__main__":
    unittest.main()
