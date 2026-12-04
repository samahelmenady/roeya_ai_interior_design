"""Unit and integration tests for design_schema and prompt_builder."""

import unittest

from backend.features.interior_design.schema import (
    normalize_extended_fields,
    resolve_preference_conflicts,
    validate_design_request,
)
from backend.features.interior_design.prompt_builder import (
    build_structured_image_prompt,
    translate_arabic_terms,
    validate_prompt,
)


class DesignSchemaAndPromptBuilderTests(unittest.TestCase):
    def test_validate_required_fields(self):
        self.assertEqual(len(validate_design_request({})), 3)
        self.assertEqual(
            validate_design_request({
                "project_type": "residential",
                "project_name": "My Villa",
                "space_type": "Living Room",
            }),
            [],
        )

    def test_extended_aliases_and_conflict_resolution(self):
        raw = {
            "project_type": "residential",
            "project_name": "Beach Apt",
            "space_type": "Bedroom",
            "additionalPrefs": "مستوحى من البحر",
            "propertyTier": "luxury",
            "preferred_colors": ["blue", "red", "white"],
            "colors_to_avoid": ["red"],
            "width": 1030,
        }
        norm = normalize_extended_fields(raw)
        self.assertEqual(norm["additional_prefs"], "مستوحى من البحر")
        self.assertEqual(norm["property_tier"], "luxury")

        resolved, notes = resolve_preference_conflicts(norm)
        self.assertEqual(resolved["preferred_colors"], ["blue", "white"])
        self.assertEqual(resolved["width"], 1024)
        self.assertEqual(len(notes), 1)

    def test_prompt_builder_reflects_all_choices_and_single_change(self):
        base_user = {
            "project_type": "residential",
            "space_type": "غرفة معيشة",
            "property_tier": "luxury",
            "interior_style": "Modern Japandi",
            "mood": "calm",
            "area": "45 sqm",
            "preferred_colors": ["beige", "olive"],
            "colors_to_avoid": ["neon pink"],
            "materials": ["خشب طبيعي", "linen"],
            "furniture_requirements": ["L-shaped sofa", "coffee table"],
            "lighting": {"temperature": "warm", "purpose": "relaxing", "fixtures": ["LED strip"]},
            "additional_prefs": "بدون زحمة",
        }
        p1 = build_structured_image_prompt({}, base_user)
        self.assertIn("living room", p1.lower())
        self.assertIn("luxury", p1.lower())
        self.assertIn("modern japandi", p1.lower())
        self.assertIn("natural wood", p1.lower())
        self.assertIn("l-shaped sofa", p1.lower())
        self.assertIn("warm color temperature", p1.lower())
        self.assertIn("uncluttered clean layout", p1.lower())
        self.assertIn("strictly avoid colors: neon pink", p1.lower())

        # Changing one field updates prompt without losing other preferences
        mod_user = {**base_user, "interior_style": "Scandinavian"}
        p2 = build_structured_image_prompt({}, mod_user)
        self.assertIn("scandinavian", p2.lower())
        self.assertNotIn("modern japandi", p2.lower())
        self.assertIn("l-shaped sofa", p2.lower())
        self.assertIn("strictly avoid colors: neon pink", p2.lower())

    def test_prompt_validation(self):
        validate_prompt("A" * 50, 1024, 1024)
        with self.assertRaises(ValueError):
            validate_prompt("", 1024, 1024)
        with self.assertRaises(ValueError):
            validate_prompt("A" * 50, 1023, 1024)


if __name__ == "__main__":
    unittest.main()
