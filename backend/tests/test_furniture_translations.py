"""Tests for centralized Arabic translations, 100% dataset coverage, and ML parity."""

from __future__ import annotations

import re
import unittest

from backend.app import app
from backend.features.furniture.catalog_service import UI_CATEGORIES, get_filters, load_furniture_catalog
from backend.features.furniture.prediction_service import predict_furniture_price
from backend.features.furniture.translations import (
    IKEA_SERIES_NAMES,
    audit_translation_coverage,
    translate_color_spec,
    translate_furniture_type,
    translate_material,
    translate_subcategory,
)


class TestFurnitureTranslations(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = load_furniture_catalog()
        cls.client = app.test_client()

    def test_100_percent_catalog_translation_coverage(self):
        audit = audit_translation_coverage(self.df)
        self.assertEqual(audit["missing_items"], 0, f"Untranslated items: {audit['untranslated']}")
        self.assertEqual(audit["coverage_pct"], 100.0)
        self.assertEqual(audit["duplicate_subcategory_translations"], {})
        self.assertEqual(audit["unused_keys"]["subcategories"], [])
        self.assertEqual(audit["unused_keys"]["furniture_type_parts"], [])
        self.assertEqual(audit["unused_keys"]["materials"], [])

    def test_required_domain_examples(self):
        self.assertEqual(translate_furniture_type("Dining chairs"), "كراسي طعام")
        self.assertEqual(translate_furniture_type("Coffee tables"), "طاولات قهوة")
        self.assertEqual(translate_furniture_type("End tables & side tables"), "طاولات جانبية")
        self.assertEqual(translate_furniture_type("BEKVÄMKitchen cart"), "BEKVÄM — عربة مطبخ")
        self.assertEqual(translate_material("Solid wood"), "خشب مصمت")
        self.assertEqual(translate_material("Particleboard"), "خشب حبيبي")
        self.assertEqual(translate_subcategory("TV & media furniture"), "وحدات تلفزيون ووسائط")

    def test_color_spec_filters_across_all_categories(self):
        leftovers = []
        for cat in UI_CATEGORIES:
            f = get_filters(cat["id"])
            for col in f["colors"]:
                ar = translate_color_spec(col)
                self.assertTrue(ar.strip(), f"Empty color translation for {col!r}")
                self.assertNotIn("undefined", ar.lower())
                self.assertNotIn("null", ar.lower())
                words = re.findall(r"[A-Za-zÅÄÖÜØÆåäöüøæ]+", ar)
                unknown = [
                    w for w in words
                    if w.lower() not in IKEA_SERIES_NAMES and w.lower() not in ("x", "twin")
                ]
                if unknown:
                    leftovers.append((col, ar, unknown))
        self.assertEqual(leftovers, [], f"Untranslated color tokens: {leftovers[:10]}")

    def test_routes_preserve_internal_values_and_return_arabic_labels(self):
        cat_res = self.client.get("/furniture/categories")
        self.assertEqual(cat_res.status_code, 200)
        cats = cat_res.get_json()["categories"]
        self.assertEqual(len(cats), 12)
        for c in cats:
            self.assertIn("id", c)
            self.assertIn("name", c)
            self.assertIn("name_ar", c)
            self.assertTrue(c["name_ar"])

        flt_res = self.client.get("/furniture/filters?category=tables_chairs")
        self.assertEqual(flt_res.status_code, 200)
        flt = flt_res.get_json()
        self.assertIn("Dining furniture", flt["subcategories"])
        self.assertEqual(flt["labels_ar"]["subcategories"]["Dining furniture"], "أثاث طعام وسفرة")
        self.assertEqual(flt["labels_ar"]["materials"]["Solid wood"], "خشب مصمت")

    def test_prediction_parity_and_recommendation_arabic_fields(self):
        payload = {
            "category": "tables_chairs",
            "subcategory": "Dining furniture",
            "furniture_type": "Dining chairs",
            "material": "Solid wood",
            "color": "white",
        }
        direct_pred = predict_furniture_price(payload)
        api_pred_res = self.client.post("/furniture/predict", json=payload)
        self.assertEqual(api_pred_res.status_code, 200)
        api_pred = api_pred_res.get_json()
        self.assertEqual(api_pred["predicted_price_egp"], direct_pred["predicted_price_egp"])

        rec_res = self.client.post(
            "/furniture/recommend",
            json={**payload, "predicted_price_egp": api_pred["predicted_price_egp"], "limit": 4},
        )
        self.assertEqual(rec_res.status_code, 200)
        rec_data = rec_res.get_json()
        self.assertGreater(len(rec_data["recommendations"]), 0)
        for item in rec_data["recommendations"]:
            self.assertTrue(item.get("category_ar"))
            self.assertTrue(item.get("material_ar"))
            self.assertTrue(item.get("specifications_ar"))


if __name__ == "__main__":
    unittest.main()
