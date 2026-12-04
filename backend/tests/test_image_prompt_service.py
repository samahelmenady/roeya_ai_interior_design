import unittest
from unittest.mock import patch, MagicMock
from urllib.parse import unquote
import os
import sys

# ── add backend to path ───────────────────────────────────────────────────────
BACKEND_DIR = os.path.join(os.path.dirname(__file__))
sys.path.insert(0, os.path.abspath(BACKEND_DIR))

from backend.features.interior_design.image_generation import (
    build_pollinations_safe_prompt,
    generate_design_image,
)


class PollinationsSafePromptTest(unittest.TestCase):
    """Tests for build_pollinations_safe_prompt and generate_design_image."""

    def _make_concept(self, **overrides):
        """Return a minimal concept dict for use in tests."""
        base = {
            "space_type": "living room",
            "style_direction": "Modern Luxury",
            "mood": "Calm",
            "preferred_colors": ["blue", "white", "light wood"],
            "colors_to_avoid": ["red", "black"],
            "materials": [
                {"name": "wood"},
                {"name": "fabric"},
                {"name": "glass"},
            ],
            "furniture_suggestions": [
                "comfortable sofa",
                "coffee table",
                "TV wall",
                "storage unit",
            ],
            "lighting_suggestions": [
                "warm hidden LED",
                "medium natural light",
                "pendant lights",
            ],
            "image_generation_prompt": "",
            "negative_prompt": "",
        }
        base.update(overrides)
        return base

    def _make_user_data(self, **overrides):
        """Return a minimal user_data dict for use in tests."""
        base = {
            "project_name": "Blue Lounge",
            "project_type": "residential",
            "space_type": "living room",
            "personal_inspiration": None,
        }
        base.update(overrides)
        return base

    def test_safe_prompt_is_short_english_and_keeps_core_constraints(self):
        concept = self._make_concept()
        user_data = self._make_user_data()

        safe_prompt = build_pollinations_safe_prompt(concept, user_data, max_chars=600)

        self.assertLessEqual(len(safe_prompt), 600)
        self.assertTrue(safe_prompt.isascii())

        # Core style and mood
        self.assertIn("Modern Luxury", safe_prompt)
        self.assertIn("Calm", safe_prompt)

        # Quality markers
        self.assertIn("photorealistic", safe_prompt.lower())
        self.assertIn("wide-angle", safe_prompt.lower())
        self.assertIn("architectural visualization", safe_prompt.lower())
        self.assertIn("no people", safe_prompt.lower())

    def test_safe_prompt_includes_preferred_colors(self):
        concept = self._make_concept()
        user_data = self._make_user_data()

        safe_prompt = build_pollinations_safe_prompt(concept, user_data)

        self.assertIn("blue", safe_prompt.lower())
        self.assertIn("white", safe_prompt.lower())
        self.assertIn("light wood", safe_prompt.lower())

    def test_safe_prompt_includes_avoided_colors(self):
        concept = self._make_concept()
        user_data = self._make_user_data()

        safe_prompt = build_pollinations_safe_prompt(concept, user_data)

        self.assertIn("red", safe_prompt.lower())
        self.assertIn("black", safe_prompt.lower())

    def test_generate_design_image_returns_expected_keys(self):
        """generate_design_image should always return the required keys."""
        concept = self._make_concept(
            image_generation_prompt=(
                "Photorealistic interior design render of a living room, "
                "Modern Luxury style, Calm atmosphere, blue and white palette."
            ),
            negative_prompt="distorted furniture, watermark",
        )
        user_data = self._make_user_data()

        # Mock Cloudflare to return a successful result, avoiding live API calls.
        mock_cf_result = {
            "image_generation_status": "success",
            "image_provider": "cloudflare_flux2_klein",
            "image_base64": "TEST_BASE64_DATA",
            "image_mime_type": "image/png",
            "image_url": None,
            "image_url_prompt": "test prompt",
            "cf_model": "@cf/black-forest-labs/flux-2-klein-9b",
            "cf_flow": "text_only",
        }
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=True), \
             patch("backend.providers.cloudflare_provider.generate_image", return_value=mock_cf_result):
            result = generate_design_image(concept, user_data)

        for key in (
            "image_generation_status",
            "image_provider",
            "image_url",
            "image_url_prompt",
        ):
            self.assertIn(key, result)

        self.assertEqual(result["image_provider"], "cloudflare_flux2_klein")
        self.assertIsNone(result["image_url"])  # CF returns base64, not a URL
        # The prompt used in the response must be within reasonable length
        if result.get("image_url_prompt"):
            self.assertLessEqual(len(result["image_url_prompt"]), 900)


if __name__ == "__main__":
    unittest.main()
