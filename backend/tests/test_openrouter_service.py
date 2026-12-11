"""Unit tests for OpenRouter image generation provider (mocked HTTP)."""

from __future__ import annotations

import base64
from unittest.mock import MagicMock, patch

import pytest
import requests

from backend.features.interior_design.image_generation import generate_design_image
from backend.providers import openrouter_provider


def _sample_concept():
    return {
        "style_direction": "Modern",
        "space_type": "living room",
        "image_generation_prompt": "Modern living room with warm lighting.",
    }


def _sample_user_data(with_space=True, with_logo=False):
    uploads = {}
    if with_space:
        uploads["spacePhoto"] = "data:image/jpeg;base64," + base64.b64encode(b"fake-space").decode()
    if with_logo:
        uploads["brandLogo"] = "data:image/png;base64," + base64.b64encode(b"fake-logo").decode()
    return {
        "space_type": "living room",
        "interior_style": "Modern",
        "brand_name": "ROEYA",
        "uploads": uploads,
    }


def test_missing_openrouter_key_returns_clear_error(monkeypatch):
    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "")
    res = generate_design_image(_sample_concept(), _sample_user_data())
    assert res["image_generation_status"] == "failed"
    assert res["image_provider"] == "openrouter"
    assert res["error_type"] == "OPENROUTER_NOT_CONFIGURED"
    assert "OPENROUTER_API_KEY" in res["image_generation_error"]


def test_openrouter_success_b64_json(monkeypatch):
    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {
        "data": [{"b64_json": "AAAA"}],
        "usage": {"cost": 0.018},
    }
    with patch("backend.providers.openrouter_provider.requests.post", return_value=mock_resp) as mock_post:
        res = generate_design_image(_sample_concept(), _sample_user_data(with_space=True, with_logo=True))

    assert res["image_generation_status"] == "success"
    assert res["image_provider"] == "openrouter"
    assert res["image_base64"] == "AAAA"
    sent_payload = mock_post.call_args.kwargs["json"]
    assert sent_payload["model"] == "bytedance-seed/seedream-5-0-flash"
    assert sent_payload["n"] == 1
    assert len(sent_payload["input_references"]) == 2


def test_openrouter_success_url_download(monkeypatch):
    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    post_resp = MagicMock()
    post_resp.status_code = 200
    post_resp.json.return_value = {"data": [{"url": "https://cdn.example.com/out.png"}]}

    get_resp = MagicMock()
    get_resp.status_code = 200
    get_resp.content = b"png-bytes"
    get_resp.headers = {"Content-Type": "image/png"}

    with patch("backend.providers.openrouter_provider.requests.post", return_value=post_resp), \
         patch("backend.providers.openrouter_provider.requests.get", return_value=get_resp):
        res = generate_design_image(_sample_concept(), _sample_user_data(with_space=False))

    assert res["image_generation_status"] == "success"
    assert res["image_base64"] == base64.b64encode(b"png-bytes").decode()
    assert res["image_mime_type"] == "image/png"


@pytest.mark.parametrize(
    "status_code,expected_error_type",
    [
        (401, "OPENROUTER_AUTH_ERROR"),
        (402, "OPENROUTER_QUOTA_ERROR"),
        (429, "OPENROUTER_RATE_LIMIT"),
        (400, "OPENROUTER_INVALID_REQUEST"),
        (503, "OPENROUTER_TRANSIENT"),
    ],
)
def test_openrouter_http_errors(monkeypatch, status_code, expected_error_type):
    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    mock_resp = MagicMock()
    mock_resp.status_code = status_code
    with patch("backend.providers.openrouter_provider.requests.post", return_value=mock_resp):
        res = generate_design_image(_sample_concept(), _sample_user_data())
    assert res["image_generation_status"] == "failed"
    assert res["error_type"] == expected_error_type


def test_openrouter_timeout_does_not_retry(monkeypatch):
    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    with patch("backend.providers.openrouter_provider.requests.post", side_effect=requests.Timeout("timed out")) as mock_post:
        res = generate_design_image(_sample_concept(), _sample_user_data())
    assert res["image_generation_status"] == "failed"
    assert res["error_type"] == "OPENROUTER_TIMEOUT"
    assert mock_post.call_count == 1


def test_openrouter_invalid_json_response(monkeypatch):
    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.side_effect = ValueError("bad json")
    with patch("backend.providers.openrouter_provider.requests.post", return_value=mock_resp):
        res = generate_design_image(_sample_concept(), _sample_user_data())
    assert res["image_generation_status"] == "failed"
    assert res["error_type"] == "OPENROUTER_INVALID_RESPONSE"


def test_openrouter_prompt_reflects_all_ui_selections(monkeypatch):
    from backend.features.interior_design.concept_service import normalize_user_payload
    from backend.features.interior_design.schema import (
        normalize_extended_fields,
        resolve_preference_conflicts,
    )

    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    ui_payload = {
        "spaceType": "غرفة نوم",
        "interiorStyle": "Scandinavian",
        "mood": "calm",
        "preferredColors": "أبيض وبيج",
        "avoidColors": "red, neon",
        "materials": "natural oak wood, linen",
        "furnitureRequirements": "bed, desk",
        "lighting": {"temperature": "warm", "natural_light": "large window"},
        "personalInspiration": "coastal calm",
        "brandName": "ROEYA Studio",
        "uploads": {
            "spacePhoto": "data:image/jpeg;base64," + base64.b64encode(b"space").decode(),
            "brandLogo": "data:image/png;base64," + base64.b64encode(b"logo").decode(),
        },
    }
    user_data = normalize_extended_fields(normalize_user_payload(ui_payload))
    user_data, _ = resolve_preference_conflicts(user_data)

    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {"data": [{"b64_json": "AAAA"}]}

    with patch("backend.providers.openrouter_provider.requests.post", return_value=mock_resp) as mock_post:
        res = generate_design_image(_sample_concept(), user_data)

    assert res["image_generation_status"] == "success"
    sent_payload = mock_post.call_args.kwargs["json"]
    prompt = sent_payload["prompt"]
    assert "bedroom" in prompt.lower()
    assert "scandinavian" in prompt.lower()
    assert "calm" in prompt.lower()
    assert "white" in prompt.lower() or "beige" in prompt.lower()
    assert "strictly avoid colors: red, neon" in prompt.lower()
    assert "natural oak wood" in prompt.lower()
    assert "bed, desk" in prompt.lower()
    assert "warm color temperature" in prompt.lower()
    assert "coastal calm" in prompt.lower()
    assert "image 0 is the existing space" in prompt.lower()
    assert "image 1 is the brand logo" in prompt.lower()
    assert len(sent_payload["input_references"]) == 2


def test_openrouter_strict_palette_hex_rgb_and_reference_image(monkeypatch):
    from backend.features.interior_design.concept_service import (
        build_fallback_design_concept,
        normalize_user_payload,
    )

    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    ui_payload = {
        "projectType": "residential",
        "projectName": "Navy Lounge",
        "spaceType": "living room",
        "interiorStyle": "Modern",
        "prefColors": "Modern Navy (#162B4E, #FAF6F0, #CF5738, #EBDCCB, #275284)",
        "colorPaletteMeta": {
            "id": "modern-navy",
            "name": "Modern Navy",
            "colors": ["#162B4E", "#FAF6F0", "#CF5738", "#EBDCCB", "#275284"],
            "image": "assets/Color Palette/02_Modern_Navy.png",
        },
        "uploads": {
            "spacePhoto": "data:image/jpeg;base64," + base64.b64encode(b"space").decode(),
        },
    }
    user_data = normalize_user_payload(ui_payload)
    fallback = build_fallback_design_concept(user_data)
    fallback_hexes = {c["hex"].upper() for c in fallback["color_palette"]}
    assert "#162B4E" in fallback_hexes
    assert "#CF5738" in fallback_hexes

    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {"data": [{"b64_json": "AAAA"}]}

    with patch("backend.providers.openrouter_provider.requests.post", return_value=mock_resp) as mock_post:
        res = generate_design_image(fallback, user_data)

    assert res["image_generation_status"] == "success"
    sent_payload = mock_post.call_args.kwargs["json"]
    prompt = sent_payload["prompt"]
    assert "#162B4E (RGB 22,43,78)" in prompt
    assert "#CF5738 (RGB 207,87,56)" in prompt
    assert "strict mandatory color palette" in prompt.lower()
    assert "image 1 is the strict color palette reference" in prompt.lower()
    assert len(sent_payload["input_references"]) == 2

    # Path traversal must be rejected
    assert openrouter_provider._load_palette_reference_uri(
        {"color_palette_meta": {"image": "../../.env"}}
    ) is None


def test_openrouter_download_timeout_separated_from_generation_timeout(monkeypatch):
    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    post_resp = MagicMock()
    post_resp.status_code = 200
    post_resp.headers = {"x-request-id": "req-123"}
    post_resp.json.return_value = {
        "id": "gen-456",
        "data": [{"url": "https://cdn.example.com/out.png"}],
        "usage": {"cost": 0.018},
    }

    with patch("backend.providers.openrouter_provider.requests.post", return_value=post_resp), \
         patch("backend.providers.openrouter_provider.requests.get", side_effect=requests.Timeout("dl timeout")) as mock_get:
        res = generate_design_image(_sample_concept(), _sample_user_data(with_space=False))

    assert res["image_generation_status"] == "failed"
    assert res["error_type"] == "OPENROUTER_DOWNLOAD_TIMEOUT"
    assert mock_get.call_count == 1


def test_regenerate_image_endpoint_skips_gemini(monkeypatch):
    from backend.app import create_app

    app = create_app()
    client = app.test_client()

    monkeypatch.setattr(openrouter_provider, "get_openrouter_api_key", lambda: "sk-or-test")
    mock_resp = MagicMock()
    mock_resp.status_code = 200
    mock_resp.headers = {}
    mock_resp.json.return_value = {"id": "gen-789", "data": [{"b64_json": "BBBB"}]}

    with patch("backend.providers.openrouter_provider.requests.post", return_value=mock_resp):
        resp = client.post(
            "/api/regenerate-image",
            json={
                "concept": _sample_concept(),
                "user_data": {"projectType": "residential", "projectName": "Demo", "spaceType": "living room"},
            },
        )
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["image_generation_status"] == "success"
    assert data["image_base64"] == "BBBB"
    assert data["image_request_id"] == "gen-789"

    # Timeout case on /api/regenerate-image returns failed status cleanly
    with patch("backend.providers.openrouter_provider.requests.post", side_effect=requests.Timeout("slow")):
        resp_to = client.post(
            "/api/regenerate-image",
            json={
                "concept": _sample_concept(),
                "user_data": {"projectType": "residential", "projectName": "Demo", "spaceType": "living room"},
            },
        )
    assert resp_to.status_code == 200
    assert resp_to.get_json()["error_type"] == "OPENROUTER_TIMEOUT"
