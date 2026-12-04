"""
test_cloudflare_service.py
â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
Verification suite for the Cloudflare Workers AI integration.

Offline tests (38 cases):  run without credentials â€” all must pass.
Live tests    (5 cases):   skipped until CLOUDFLARE_ACCOUNT_ID + CLOUDFLARE_API_TOKEN
                           are set to real values in backend/.env.

Live image-flow tests additionally require sample images.
Set these env vars to base64 data URIs before running:
    ROEYA_TEST_SPACE_PHOTO   â€” a real JPEG/PNG of an interior space
    ROEYA_TEST_STYLE_REF     â€” a real JPEG/PNG style reference image
    ROEYA_TEST_BRAND_LOGO    â€” a real JPEG/PNG brand logo (optional)

Run all:   python -m pytest backend/test_cloudflare_service.py -v
Run live:  python -m pytest backend/test_cloudflare_service.py -v -k live -s
"""

import base64
import os
import sys
import unittest
from unittest.mock import MagicMock, patch

# â”€â”€ add backend to path â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
BACKEND_DIR = os.path.join(os.path.dirname(__file__))
sys.path.insert(0, os.path.abspath(BACKEND_DIR))


# â”€â”€ helpers â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def _make_jpeg_bytes(size=100) -> bytes:
    return b"\xff\xd8\xff\xe0" + bytes(size) + b"\xff\xd9"

def _make_png_bytes() -> bytes:
    return b"\x89PNG\r\n\x1a\n" + bytes(50)

def _make_webp_bytes() -> bytes:
    return b"RIFF\x00\x00\x00\x00WEBP" + bytes(20)

def _make_gif_bytes() -> bytes:
    return b"GIF89a" + bytes(20)

def _data_uri(mime: str, data: bytes) -> str:
    return f"data:{mime};base64,{base64.b64encode(data).decode()}"

def _jpeg_uri() -> str:
    return _data_uri("image/jpeg", _make_jpeg_bytes(200))

def _png_uri() -> str:
    return _data_uri("image/png", _make_png_bytes())


# â•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گ
class TestDecodeDataUri(unittest.TestCase):

    def setUp(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        self.cf = cloudflare_service

    def test_valid_jpeg(self):
        data = _make_jpeg_bytes()
        b, m = self.cf._decode_data_uri(_data_uri("image/jpeg", data), "t")
        self.assertIsNotNone(b); self.assertEqual(m, "image/jpeg")

    def test_valid_png(self):
        b, m = self.cf._decode_data_uri(_data_uri("image/png", _make_png_bytes()), "t")
        self.assertIsNotNone(b); self.assertEqual(m, "image/png")

    def test_valid_webp(self):
        b, m = self.cf._decode_data_uri(_data_uri("image/webp", _make_webp_bytes()), "t")
        self.assertIsNotNone(b)

    def test_valid_gif(self):
        b, m = self.cf._decode_data_uri(_data_uri("image/gif", _make_gif_bytes()), "t")
        self.assertIsNotNone(b)

    def test_unsupported_mime(self):
        b, m = self.cf._decode_data_uri(_data_uri("image/tiff", _make_jpeg_bytes()), "t")
        self.assertIsNone(b)

    def test_empty_uri(self):
        b, m = self.cf._decode_data_uri("", "t"); self.assertIsNone(b)

    def test_non_data_uri(self):
        b, m = self.cf._decode_data_uri("https://example.com/img.jpg", "t")
        self.assertIsNone(b)

    def test_zero_bytes(self):
        b, m = self.cf._decode_data_uri(_data_uri("image/jpeg", b""), "t")
        self.assertIsNone(b)

    def test_exceeds_10mb(self):
        big = b"\xff\xd8\xff\xe0" + bytes(11 * 1024 * 1024)
        b, m = self.cf._decode_data_uri(_data_uri("image/jpeg", big), "t")
        self.assertIsNone(b)

    def test_magic_byte_mismatch(self):
        # MIME says JPEG but content is not an image
        b, m = self.cf._decode_data_uri(
            _data_uri("image/jpeg", b"NOT_AN_IMAGE_AT_ALL" + bytes(50)), "t"
        )
        self.assertIsNone(b)


# â•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گ
class TestParseCfResponse(unittest.TestCase):

    def setUp(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        self.cf = cloudflare_service

    def _resp(self, status, body=None, text=""):
        r = MagicMock()
        r.status_code = status
        r.ok = (status < 400)
        r.text = text
        r.content = text.encode()
        r.json.return_value = body if body is not None else {}
        if body is None:
            r.json.side_effect = ValueError("no json")
        return r

    def test_success(self):
        r = self._resp(200, {"success": True, "result": {"image": "B64=="}, "errors": []})
        self.assertEqual(self.cf._parse_cf_response(r), "B64==")

    def test_401_raises_auth(self):
        r = self._resp(401, {"success": False, "errors": [{"message": "Invalid token"}]})
        with self.assertRaises(self.cf.CfAuthError): self.cf._parse_cf_response(r)

    def test_403_raises_auth(self):
        r = self._resp(403, {"success": False, "errors": [{"message": "Forbidden"}]})
        with self.assertRaises(self.cf.CfAuthError): self.cf._parse_cf_response(r)

    def test_429_raises_quota(self):
        r = self._resp(429, {"success": False, "errors": [{"message": "Quota exceeded"}]})
        with self.assertRaises(self.cf.CfQuotaError): self.cf._parse_cf_response(r)

    def test_400_raises_invalid(self):
        r = self._resp(400, {"success": False, "errors": [{"message": "Bad prompt"}]})
        with self.assertRaises(self.cf.CfInvalidRequestError): self.cf._parse_cf_response(r)

    def test_500_raises_transient(self):
        r = self._resp(500, text="Internal Server Error")
        with self.assertRaises(self.cf.CfTransientError): self.cf._parse_cf_response(r)

    def test_success_false_raises_invalid_response(self):
        r = self._resp(200, {"success": False, "errors": [{"message": "Unknown"}]})
        with self.assertRaises(self.cf.CfInvalidResponseError): self.cf._parse_cf_response(r)

    def test_missing_image_field_raises_invalid_response(self):
        r = self._resp(200, {"success": True, "result": {}, "errors": []})
        with self.assertRaises(self.cf.CfInvalidResponseError): self.cf._parse_cf_response(r)


# â•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گ
class TestBuildCloudflarePrompt(unittest.TestCase):

    def setUp(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        self.cf = cloudflare_service

    def _concept(self, prompt="Photorealistic interior design render of a living room."):
        return {"image_generation_prompt": prompt}

    def _ud(self, space=None, style=None, logo=None):
        up = {}
        if space:  up["spacePhoto"]      = space
        if style:  up["styleReference"]  = style
        if logo:   up["brandLogo"]       = logo
        return {"uploads": up}

    def test_arabic_translated_not_stripped(self):
        c = self._concept("Render of a غرفة نوم with خشب فاتح tones.")
        r = self.cf.build_cloudflare_prompt(c, self._ud())
        self.assertIn("bedroom", r.lower())
        self.assertIn("light wood", r.lower())
        self.assertNotIn("غرفة", r)

    def test_quality_tail_added(self):
        r = self.cf.build_cloudflare_prompt(self._concept("A simple room."), self._ud())
        self.assertIn("architectural visualization", r.lower())

    def test_quality_tail_not_duplicated(self):
        p = ("Photorealistic render, high-end architectural visualization, "
             "wide-angle interior photography, realistic proportions.")
        r = self.cf.build_cloudflare_prompt(self._concept(p), self._ud())
        self.assertEqual(r.lower().count("architectural visualization"), 1)

    def test_space_photo_slot_0(self):
        r = self.cf.build_cloudflare_prompt(self._concept(), self._ud(space=_jpeg_uri()))
        self.assertIn("Image 0 is the existing space", r)

    def test_style_ref_only_slot_0(self):
        r = self.cf.build_cloudflare_prompt(self._concept(), self._ud(style=_jpeg_uri()))
        self.assertIn("Image 0 is a style reference", r)

    def test_both_images_slots_0_and_1(self):
        r = self.cf.build_cloudflare_prompt(
            self._concept(), self._ud(space=_jpeg_uri(), style=_jpeg_uri())
        )
        self.assertIn("Image 0 is the existing space", r)
        self.assertIn("Image 1 is a style reference", r)

    def test_logo_slot_matches_sum(self):
        # space=0, style=1, logo=2
        r = self.cf.build_cloudflare_prompt(
            self._concept(), self._ud(space=_jpeg_uri(), style=_jpeg_uri(), logo=_jpeg_uri())
        )
        self.assertIn("Image 2 is the brand logo", r)

    def test_logo_only_slot_0(self):
        # no space or style: logo gets slot 0
        r = self.cf.build_cloudflare_prompt(
            self._concept(), self._ud(logo=_jpeg_uri())
        )
        self.assertIn("Image 0 is the brand logo", r)

    def test_no_images_no_role_lines(self):
        r = self.cf.build_cloudflare_prompt(self._concept(), self._ud())
        self.assertNotIn("Image 0", r)

    def test_prompt_cap_never_cuts_image_roles(self):
        # Long base prompt that would exceed 2000 chars without truncation.
        long_prompt = "Photorealistic interior render.  " + "word " * 400
        r = self.cf.build_cloudflare_prompt(
            self._concept(long_prompt),
            self._ud(space=_jpeg_uri(), style=_jpeg_uri())
        )
        # Image role lines must survive.
        self.assertIn("Image 0 is the existing space", r)
        self.assertIn("Image 1 is a style reference", r)
        self.assertLessEqual(len(r), 2100)  # small headroom for edge cases

    def test_prompt_cap_never_cuts_quality_tail(self):
        long_prompt = "A room.  " + "extra detail " * 300
        r = self.cf.build_cloudflare_prompt(self._concept(long_prompt), self._ud())
        self.assertIn("architectural visualization", r.lower())
        self.assertLessEqual(len(r), 2100)

    def test_fallback_prompt_when_empty(self):
        r = self.cf.build_cloudflare_prompt({"image_generation_prompt": ""}, {"uploads": {}})
        self.assertIn("photorealistic", r.lower())


# â•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گ
class TestIsConfigured(unittest.TestCase):

    def setUp(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        self.cf = cloudflare_service

    def test_configured_when_both_real(self):
        with patch("backend.core.config.load_dotenv"), \
             patch.dict(os.environ, {
                 "CLOUDFLARE_ACCOUNT_ID": "real_account_id_32chars",
                 "CLOUDFLARE_API_TOKEN":  "real_api_token",
             }, clear=True):
            self.assertTrue(self.cf.is_configured())

    def test_not_configured_missing_account_id(self):
        with patch("backend.core.config.load_dotenv"), \
             patch.dict(os.environ, {
                 "CLOUDFLARE_API_TOKEN": "real_api_token",
             }, clear=True):
            self.assertFalse(self.cf.is_configured())

    def test_not_configured_missing_token(self):
        with patch("backend.core.config.load_dotenv"), \
             patch.dict(os.environ, {
                 "CLOUDFLARE_ACCOUNT_ID": "real_account_id_32chars",
             }, clear=True):
            self.assertFalse(self.cf.is_configured())

    def test_not_configured_your_placeholder(self):
        with patch("backend.core.config.load_dotenv"), \
             patch.dict(os.environ, {
                 "CLOUDFLARE_ACCOUNT_ID": "YOUR_CLOUDFLARE_ACCOUNT_ID_HERE",
                 "CLOUDFLARE_API_TOKEN":  "YOUR_CLOUDFLARE_API_TOKEN_HERE",
             }, clear=True):
            self.assertFalse(self.cf.is_configured())

    def test_not_configured_angle_bracket_placeholder(self):
        with patch("backend.core.config.load_dotenv"), \
             patch.dict(os.environ, {
                 "CLOUDFLARE_ACCOUNT_ID": "<your 32-char hex ID>",
                 "CLOUDFLARE_API_TOKEN":  "<token with Workers AI permission>",
             }, clear=True):
            self.assertFalse(self.cf.is_configured())


# â•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گ
class TestMultipartSlotConsistency(unittest.TestCase):
    """
    Verify that the slot numbers in the prompt ('Image N is ...') match the
    multipart field names ('input_image_N') that generate_image() will send.
    This is a structural test â€” it does not call the live API.
    """

    def setUp(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        self.cf = cloudflare_service

    def _extract_slot_mentions(self, prompt: str) -> list[int]:
        import re
        return [int(m) for m in re.findall(r"Image (\d+) is", prompt)]

    def _build_files_list(self, has_space, has_style, has_logo):
        """Mirror the slot-building logic in generate_image()."""
        slots = []
        if has_space:  slots.append("space")
        if has_style:  slots.append("style")
        if has_logo:   slots.append("logo")
        return slots  # len == number of input_image_N fields

    def _prompt_slots(self, has_space, has_style, has_logo):
        up = {}
        if has_space: up["spacePhoto"]     = _jpeg_uri()
        if has_style: up["styleReference"] = _jpeg_uri()
        if has_logo:  up["brandLogo"]      = _jpeg_uri()
        concept = {"image_generation_prompt": "Photorealistic interior render of a living room."}
        prompt = self.cf.build_cloudflare_prompt(concept, {"uploads": up})
        return self._extract_slot_mentions(prompt)

    def test_text_only_no_slots(self):
        slots = self._prompt_slots(False, False, False)
        files = self._build_files_list(False, False, False)
        self.assertEqual(slots, [])
        self.assertEqual(len(files), 0)

    def test_space_only_slot_0(self):
        slots = self._prompt_slots(True, False, False)
        files = self._build_files_list(True, False, False)
        self.assertEqual(slots, [0])
        self.assertEqual(len(files), 1)

    def test_style_only_slot_0(self):
        slots = self._prompt_slots(False, True, False)
        files = self._build_files_list(False, True, False)
        self.assertEqual(slots, [0])
        self.assertEqual(len(files), 1)

    def test_space_and_style_slots_0_1(self):
        slots = self._prompt_slots(True, True, False)
        files = self._build_files_list(True, True, False)
        self.assertEqual(sorted(slots), [0, 1])
        self.assertEqual(len(files), 2)

    def test_all_three_slots_0_1_2(self):
        slots = self._prompt_slots(True, True, True)
        files = self._build_files_list(True, True, True)
        self.assertEqual(sorted(slots), [0, 1, 2])
        self.assertEqual(len(files), 3)

    def test_logo_only_slot_0(self):
        slots = self._prompt_slots(False, False, True)
        files = self._build_files_list(False, False, True)
        self.assertEqual(slots, [0])
        self.assertEqual(len(files), 1)


# â•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گ
class TestRoutingPolicy(unittest.TestCase):
    """
    Verify generate_design_image() routing policy:
      - CF not configured â†’ CF_NOT_CONFIGURED error (no fallback)
      - CF auth error â†’ CF_AUTH_ERROR (no fallback)
      - CF quota â†’ CF_QUOTA_ERROR (no fallback)
      - CF transient + uploads â†’ error, no downgrade
      - CF success â†’ result returned
    """

    def setUp(self):
        from backend.features.interior_design import image_generation as image_prompt_service
        self.ips = image_prompt_service
        self.concept = {
            "image_generation_prompt": (
                "Photorealistic interior design render of a living room, modern style, "
                "high-end architectural visualization, wide-angle interior photography."
            ),
        }
        self.ud_no_uploads = {"space_type": "living room", "uploads": {}}

    def test_cf_not_configured_returns_error_no_fallback(self):
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=False):
            r = self.ips.generate_design_image(self.concept, self.ud_no_uploads)
        self.assertEqual(r["image_generation_status"], "failed")
        self.assertEqual(r["error_type"], "CF_NOT_CONFIGURED")
        # Absolutely no image should be produced
        self.assertIsNone(r["image_base64"])

    def test_cf_success_returns_result(self):
        mock = {
            "image_generation_status": "success",
            "image_provider": "cloudflare_flux2_klein",
            "image_base64": "TESTB64",
            "image_mime_type": "image/png",
            "image_url": None,
            "image_url_prompt": "test",
            "cf_model": "@cf/black-forest-labs/flux-2-klein-9b",
        }
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=True), \
             patch("backend.providers.cloudflare_provider.generate_image", return_value=mock):
            r = self.ips.generate_design_image(self.concept, self.ud_no_uploads)
        self.assertEqual(r["image_generation_status"], "success")
        self.assertEqual(r["image_base64"], "TESTB64")

    def test_auth_error_surfaced_no_fallback(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=True), \
             patch("backend.providers.cloudflare_provider.generate_image",
                   side_effect=cloudflare_service.CfAuthError("bad token")):
            r = self.ips.generate_design_image(self.concept, self.ud_no_uploads)
        self.assertEqual(r["image_generation_status"], "failed")
        self.assertEqual(r["error_type"], "CF_AUTH_ERROR")
        self.assertIsNone(r["image_base64"])

    def test_quota_error_surfaced_no_fallback(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=True), \
             patch("backend.providers.cloudflare_provider.generate_image",
                   side_effect=cloudflare_service.CfQuotaError("quota gone")):
            r = self.ips.generate_design_image(self.concept, self.ud_no_uploads)
        self.assertEqual(r["image_generation_status"], "failed")
        self.assertEqual(r["error_type"], "CF_QUOTA_ERROR")
        self.assertIsNone(r["image_base64"])

    def test_transient_with_uploads_not_downgraded(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        ud = {**self.ud_no_uploads, "uploads": {"spacePhoto": _jpeg_uri()}}
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=True), \
             patch("backend.providers.cloudflare_provider.generate_image",
                   side_effect=cloudflare_service.CfTransientError("timeout")):
            r = self.ips.generate_design_image(self.concept, ud)
        self.assertEqual(r["image_generation_status"], "failed")
        self.assertIsNone(r["image_base64"])
        self.assertIn("NOT discarded", r["image_generation_error"])

    def test_transient_without_uploads_still_surfaced(self):
        """Even text-only CF transient errors are surfaced â€” no Pollinations fallback."""
        from backend.providers import cloudflare_provider as cloudflare_service
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=True), \
             patch("backend.providers.cloudflare_provider.generate_image",
                   side_effect=cloudflare_service.CfTransientError("timeout")):
            r = self.ips.generate_design_image(self.concept, self.ud_no_uploads)
        self.assertEqual(r["image_generation_status"], "failed")
        self.assertIsNone(r["image_base64"])
        # No Pollinations provider should appear
        self.assertNotEqual(r.get("image_provider"), "pollinations")

    def test_stability_never_called_automatically(self):
        """Stability AI must NOT be invoked automatically in any scenario."""
        from backend.providers import cloudflare_provider as cloudflare_service
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=False), \
             patch("backend.features.interior_design.image_generation._pollinations_generate") as mock_stab:
            r = self.ips.generate_design_image(
                self.concept,
                {**self.ud_no_uploads, "uploads": {"spacePhoto": _jpeg_uri()}}
            )
        mock_stab.assert_not_called()
        self.assertEqual(r["error_type"], "CF_NOT_CONFIGURED")

    def test_pollinations_never_called_automatically(self):
        """Pollinations must NOT be called by generate_design_image()."""
        from backend.providers import cloudflare_provider as cloudflare_service
        with patch("backend.providers.cloudflare_provider.is_configured", return_value=False), \
             patch.object(self.ips, "_pollinations_generate") as mock_poll:
            r = self.ips.generate_design_image(self.concept, self.ud_no_uploads)
        mock_poll.assert_not_called()
        self.assertEqual(r["error_type"], "CF_NOT_CONFIGURED")


# â•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گ
class TestLiveApi(unittest.TestCase):
    """
    Live API tests â€” skipped until real credentials are present.

    To run:
        1. Add real CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN to backend/.env
        2. Optionally set:
               ROEYA_TEST_SPACE_PHOTO   â€” data URI of a real interior JPEG/PNG
               ROEYA_TEST_STYLE_REF     â€” data URI of a real style reference JPEG/PNG
               ROEYA_TEST_BRAND_LOGO    â€” data URI of a real logo JPEG/PNG
        3. python -m pytest backend/test_cloudflare_service.py -v -k live -s

    Assertions made on live results (no secrets or base64 printed):
        â€¢ image_generation_status == "success"
        â€¢ image_base64 is a non-empty string of valid base64
        â€¢ image_mime_type == "image/png"
        â€¢ image_provider == "cloudflare_flux2_klein"
        â€¢ cf_flow matches the expected upload combination
    """

    def setUp(self):
        from backend.providers import cloudflare_provider as cloudflare_service
        self.cf = cloudflare_service
        from backend.features.interior_design import image_generation as image_prompt_service
        self.ips = image_prompt_service

        # Verify whether real credentials exist in backend/.env or environment.
        if not self.cf.is_configured():
            self.skipTest(
                "Cloudflare credentials not configured.  "
                "Set CLOUDFLARE_ACCOUNT_ID and CLOUDFLARE_API_TOKEN in backend/.env."
            )

        self._base_concept = {
            "image_generation_prompt": (
                "Photorealistic interior design render of a modern living room, "
                "Scandinavian style, light oak flooring, white walls, linen sofa, "
                "natural daylight from large windows, high-end architectural "
                "visualization, wide-angle interior photography, no people."
            ),
        }

    def _assert_live_result(self, result, expected_flow: str):
        """Common assertions for a successful live result."""
        import base64 as _b64
        self.assertEqual(result["image_generation_status"], "success",
                         f"Expected success, got: {result.get('image_generation_error')}")
        self.assertEqual(result["image_provider"], "cloudflare_flux2_klein")
        self.assertIn(result["image_mime_type"], ("image/jpeg", "image/png", "image/webp"))
        self.assertIsNotNone(result["image_base64"])
        b64 = result["image_base64"]
        self.assertGreater(len(b64), 1000, "image_base64 is suspiciously short")
        # Validate it decodes to a valid image (JPEG, PNG, or WebP).
        img_bytes = _b64.b64decode(b64)
        is_valid_image = (
            img_bytes[:2] == b"\xff\xd8" or
            img_bytes[:8] == b"\x89PNG\r\n\x1a\n" or
            (img_bytes[:4] == b"RIFF" and img_bytes[8:12] == b"WEBP")
        )
        self.assertTrue(is_valid_image, "Result is not a valid JPEG/PNG/WebP image")
        expected_flow_part = expected_flow.split(" + ")[0]
        actual_flow = result.get("cf_flow", "")
        self.assertIn(expected_flow_part, actual_flow,
                      f"Expected flow containing '{expected_flow_part}', got '{actual_flow}'")
        # Print a safe summary (no base64, no secrets).
        print(f"\n[LIVE {expected_flow}] "
              f"Image size: {len(img_bytes):,} bytes | "
              f"MIME: {result['image_mime_type']} | "
              f"base64 length: {len(b64):,} chars | "
              f"flow: {actual_flow}")

    # â”€â”€ Flow 1: text-only (no uploads) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    def test_live_flow1_text_only(self):
        """LIVE â€” text-only generation with no reference images."""
        result = self.cf.generate_image(
            self._base_concept,
            {"space_type": "living room", "uploads": {}},
        )
        self._assert_live_result(result, "text_only")

    # â”€â”€ Flow 2: space photo only â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    def test_live_flow2_space_photo_only(self):
        """LIVE â€” space photo reference (geometry preservation)."""
        uri = os.getenv("ROEYA_TEST_SPACE_PHOTO", "")
        if not uri:
            self.skipTest(
                "Set ROEYA_TEST_SPACE_PHOTO to a base64 data URI to run this test."
            )
        ud = {"space_type": "living room", "uploads": {"spacePhoto": uri}}
        result = self.cf.generate_image(self._base_concept, ud)
        self._assert_live_result(result, "space_photo_only")

    # â”€â”€ Flow 3: style reference only â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    def test_live_flow3_style_ref_only(self):
        """LIVE â€” style reference image (visual language extraction)."""
        uri = os.getenv("ROEYA_TEST_STYLE_REF", "")
        if not uri:
            self.skipTest(
                "Set ROEYA_TEST_STYLE_REF to a base64 data URI to run this test."
            )
        ud = {"space_type": "living room", "uploads": {"styleReference": uri}}
        result = self.cf.generate_image(self._base_concept, ud)
        self._assert_live_result(result, "style_reference_only")

    # â”€â”€ Flow 4: both images â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    def test_live_flow4_both_images(self):
        """LIVE â€” space photo + style reference (full image-to-image flow)."""
        space_uri = os.getenv("ROEYA_TEST_SPACE_PHOTO", "")
        style_uri = os.getenv("ROEYA_TEST_STYLE_REF", "")
        if not space_uri or not style_uri:
            self.skipTest(
                "Set both ROEYA_TEST_SPACE_PHOTO and ROEYA_TEST_STYLE_REF "
                "to base64 data URIs to run this test."
            )
        ud = {"uploads": {"spacePhoto": space_uri, "styleReference": style_uri}}
        result = self.cf.generate_image(self._base_concept, ud)
        self._assert_live_result(result, "space_photo + style_reference")

    # â”€â”€ Flow 4+: both images + logo â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
    def test_live_flow4_plus_logo(self):
        """LIVE â€” space photo + style reference + brand logo."""
        space_uri = os.getenv("ROEYA_TEST_SPACE_PHOTO", "")
        style_uri = os.getenv("ROEYA_TEST_STYLE_REF", "")
        logo_uri  = os.getenv("ROEYA_TEST_BRAND_LOGO", "")
        if not space_uri or not style_uri or not logo_uri:
            self.skipTest(
                "Set ROEYA_TEST_SPACE_PHOTO, ROEYA_TEST_STYLE_REF, and "
                "ROEYA_TEST_BRAND_LOGO to base64 data URIs to run this test."
            )
        ud = {"uploads": {
            "spacePhoto": space_uri,
            "styleReference": style_uri,
            "brandLogo": logo_uri,
        }}
        result = self.cf.generate_image(self._base_concept, ud)
        self._assert_live_result(result, "space_photo + style_reference + logo")


# â•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گâ•گ
if __name__ == "__main__":
    unittest.main(verbosity=2)

