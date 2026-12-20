"""Offline tests for the geolocation toolkit."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

import pytest
from PIL import Image

from ctf_hunter_mcp import geolocation as geo

CHALLENGE_IMAGE = Path("/mnt/hgfs/CTF/AICA/Got Lost.jpg")


def test_flag_format_and_parse_roundtrip():
    flagged = geo.format_geo_flag(11.50004, 104.80002)
    assert flagged["value"] == "AICA{11.5000,104.8000}"
    parsed = geo.parse_geo_flag(flagged["value"])
    assert parsed["ok"] is True
    assert parsed["lat"] == pytest.approx(11.5000)
    assert parsed["lon"] == pytest.approx(104.8000)
    assert parsed["lat_decimals"] == 4
    assert parsed["lon_decimals"] == 4


def test_flag_parse_rejects_out_of_range():
    parsed = geo.parse_geo_flag("AICA{95.0000,104.8000}")
    assert parsed["ok"] is False
    assert parsed["errors"]


def test_pluscode_encodes_and_decodes():
    code = geo.pluscode_encode(11.5000, 104.8000)
    decoded = geo.pluscode_decode(code)
    assert decoded["lat"] == pytest.approx(11.5000, abs=0.0005)
    assert decoded["lon"] == pytest.approx(104.8000, abs=0.0005)


def test_solar_position_phnom_penh_late_afternoon():
    when = datetime(2026, 12, 2, 9, 51, 42, tzinfo=timezone.utc)
    sun = geo.solar_position(11.55, 104.83, when)
    assert 180 < sun["azimuth_deg"] < 300
    assert 0 < sun["elevation_deg"] < 30
    assert sun["shadow_heading_deg"] == pytest.approx((sun["azimuth_deg"] + 180) % 360, abs=0.01)


def test_polyline_distance():
    geometry = [
        {"lat": 11.5000, "lon": 104.8000},
        {"lat": 11.5000, "lon": 104.8010},
    ]
    distance = geo._polyline_distance_m(11.5001, 104.8005, geometry)
    assert 5 < distance < 20


def test_ocr_variants_are_bounded():
    image = Image.new("RGB", (800, 400), "white")
    variants = geo._ocr_variants(image, max_side=1200)
    assert variants
    assert all(max(variant.size) <= 4000 for _, variant in variants)
    assert len(variants) <= 4


def test_tile_mosaic_rejects_invalid_bbox(tmp_path):
    result = geo.tile_mosaic(11.6, 11.5, 104.8, 104.9, cache_dir=tmp_path, zoom=12)
    assert result["ok"] is False
    assert "bbox" in result["error"]


def test_reverse_image_without_keys_reports_configuration(tmp_path, monkeypatch):
    for key in ("GOOGLE_VISION_API_KEY", "BING_SEARCH_KEY", "CTF_HUNTER_GOOGLE_VISION_API_KEY"):
        monkeypatch.delenv(key, raising=False)
    image = tmp_path / "x.jpg"
    Image.new("RGB", (32, 32), "white").save(image)
    monkeypatch.setattr(
        geo,
        "browser_reverse_image",
        lambda *args, **kwargs: {"ok": False, "error": "disabled in test"},
    )
    result = geo.reverse_image_search(image, cache_dir=tmp_path)
    assert result["ok"] is False
    assert result["configured"]["google_vision"] is False
    assert result["configured"]["bing"] is False
    assert result["configured"]["google_lens_browser"] is True


def test_streetview_without_key_reports_configuration(tmp_path, monkeypatch):
    monkeypatch.delenv("GOOGLE_MAPS_API_KEY", raising=False)
    result = geo.streetview_lookup(11.5, 104.8, cache_dir=tmp_path)
    assert result["ok"] is False
    assert result["configured"] is False


def test_corridor_scan_ranks_tower_next_to_road_and_canal(tmp_path, monkeypatch):
    payload = {
        "ok": True,
        "elements": [
            {"type": "node", "id": 1, "lat": 11.5000, "lon": 104.8000, "tags": {"power": "tower"}},
            {
                "type": "way",
                "id": 2,
                "geometry": [{"lat": 11.5000, "lon": 104.7980}, {"lat": 11.5000, "lon": 104.8020}],
                "tags": {"highway": "primary", "name": "Road", "ref": "4"},
            },
            {
                "type": "way",
                "id": 3,
                "geometry": [{"lat": 11.4990, "lon": 104.7990}, {"lat": 11.4990, "lon": 104.8010}],
                "tags": {"waterway": "canal", "name": "Canal"},
            },
            {
                "type": "way",
                "id": 4,
                "geometry": [{"lat": 11.5000, "lon": 104.7990}, {"lat": 11.5000, "lon": 104.8010}],
                "tags": {"power": "line", "voltage": "230000"},
            },
        ],
    }
    monkeypatch.setattr(geo, "overpass", lambda *args, **kwargs: payload)
    result = geo.corridor_scan(11.5000, 104.8000, cache_dir=tmp_path, radius_m=1000)
    assert result["ok"] is True
    assert result["candidates"]
    top = result["candidates"][0]
    assert top["tower_id"] == 1
    assert top["road_ref"] == "4"
    assert top["water_type"] == "canal"
    assert top["road_distance_m"] < 10
    assert top["water_distance_m"] < 120
    assert top["score"] > 50


def test_scene_report_formats_exif_candidate(tmp_path, monkeypatch):
    image = tmp_path / "x.jpg"
    Image.new("RGB", (32, 32), "white").save(image)
    monkeypatch.setattr(
        geo,
        "exif_report",
        lambda *args, **kwargs: {
            "ok": True,
            "make": "Test",
            "timestamp": "2026-12-02T16:51:42+07:00",
            "gps": {"lat": 11.5000, "lon": 104.8000},
            "sun": {},
        },
    )
    monkeypatch.setattr(
        geo,
        "ocr_image",
        lambda *args, **kwargs: {"ok": False, "variants": [], "best": None},
    )
    monkeypatch.setattr(geo, "vlm_describe", lambda *args, **kwargs: {"ok": False, "configured": False})
    monkeypatch.setattr(
        geo,
        "reverse_image_search",
        lambda *args, **kwargs: {"ok": False, "configured": False},
    )
    report = geo.scene_report(image, cache_dir=tmp_path, allow_network=False)
    assert report["ok"] is True
    assert report["flag_candidates"][0]["flag"] == "AICA{11.5000,104.8000}"


@pytest.mark.skipif(not CHALLENGE_IMAGE.is_file(), reason="challenge image not present")
def test_exif_report_on_challenge_image():
    report = geo.exif_report(CHALLENGE_IMAGE, lat=11.55, lon=104.83)
    assert report["make"] == "samsung"
    assert report["model"] == "SM-S908N"
    assert report["timestamp"].startswith("2026-12-02T16:51:42")
    assert report["gps"] is None
    assert report["sun"]["azimuth_deg"] > 200
