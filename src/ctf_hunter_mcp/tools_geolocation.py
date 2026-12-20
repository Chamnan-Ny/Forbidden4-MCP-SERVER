"""MCP tools for image geolocation and map-backed OSINT.

These tools are intentionally explicit about what is configured. A missing API
key, a lack of Street View coverage, or failed OCR is reported as such; the
tools never invent a coordinate or a platform acceptance.
"""

from __future__ import annotations

import json
import logging
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any

from . import geolocation as geo
from .app import mcp
from .runtime import get_runtime
from .workspace import resolve_attachment, validate_import_path

LOG = logging.getLogger(__name__)

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".tif", ".tiff", ".webp", ".bmp", ".heic"}


def _error(code: str, message: str, hint: str = "") -> dict[str, Any]:
    return {"ok": False, "error": {"code": code, "message": message, "hint": hint}}


def _runtime():
    """Load settings and project .env values into the provider env vars."""
    runtime = get_runtime()
    settings = runtime.settings
    mapping = {
        "GOOGLE_MAPS_API_KEY": settings.google_maps_api_key,
        "GOOGLE_VISION_API_KEY": settings.google_vision_api_key,
        "BING_SEARCH_KEY": settings.bing_search_key,
        "MAPILLARY_TOKEN": settings.mapillary_token,
        "VLM_API_KEY": settings.vlm_api_key,
        "VLM_BASE_URL": settings.vlm_base_url,
        "VLM_MODEL": settings.vlm_model,
        "OLLAMA_HOST": settings.ollama_host,
    }
    for name, value in mapping.items():
        if value and not os.environ.get(name):
            os.environ[name] = str(value)
    return runtime


def _challenge(challenge_id: str) -> dict:
    runtime = _runtime()
    record = runtime.db.get_challenge(challenge_id) if challenge_id else None
    if challenge_id and not record:
        raise ValueError(f"challenge not found: {challenge_id}")
    return record or {}


def _image_path(
    *,
    challenge_id: str = "",
    image_path: str = "",
    relative_path: str = "",
) -> Path:
    runtime = _runtime()
    challenge = _challenge(challenge_id)
    if challenge and relative_path:
        return resolve_attachment(challenge, relative_path)
    if image_path:
        candidate = Path(image_path).expanduser()
        if not candidate.is_absolute():
            if challenge:
                return resolve_attachment(challenge, image_path)
            candidate = Path.cwd() / candidate
        return validate_import_path(candidate, runtime.settings)
    if challenge:
        workspace = Path(challenge["workspace"])
        for attachment in runtime.db.list_attachments(challenge_id):
            stored = Path(attachment.get("stored_path", ""))
            path = stored if stored.is_absolute() else workspace / stored
            if path.is_file() and (
                attachment.get("kind") == "image" or path.suffix.lower() in IMAGE_SUFFIXES
            ):
                return path
    raise ValueError(
        "provide image_path or challenge_id with an image attachment; "
        "supported: " + ", ".join(sorted(IMAGE_SUFFIXES))
    )


def _output_path(out_path: str, *, challenge_id: str = "", prefix: str = "geo") -> Path:
    runtime = _runtime()
    if out_path:
        candidate = Path(out_path).expanduser().resolve()
        allowed = [
            runtime.settings.workspace,
            runtime.settings.reports_dir,
            runtime.settings.challenges_dir,
            runtime.settings.cache_dir,
            Path("/tmp"),
        ]
        allowed.extend(runtime.settings.import_root_paths)
        for root in allowed:
            try:
                candidate.relative_to(root)
                return candidate
            except ValueError:
                continue
        raise ValueError(f"out_path must stay under workspace, reports, cache, /tmp, or import roots: {candidate}")
    if challenge_id:
        challenge = _challenge(challenge_id)
        if challenge:
            directory = Path(challenge["workspace"]) / "evidence"
            directory.mkdir(parents=True, exist_ok=True)
            return directory / f"{prefix}_{int(__import__('time').time())}.png"
    return runtime.settings.cache_dir / f"{prefix}_{int(__import__('time').time())}.png"


@mcp.tool()
def geo_exif(
    challenge_id: str = "",
    image_path: str = "",
    relative_path: str = "",
    sun: bool = True,
    lat: float | None = None,
    lon: float | None = None,
) -> dict[str, Any]:
    """Read EXIF/Geotag data and compute the capture-time sun/shadow heading.

    Use this first on any geolocation photo. It reports camera, timestamp,
    offset, GPS, digital zoom, field of view, and (when GPS exists) the solar
    azimuth/elevation so shadows can orient the road.
    """
    try:
        path = _image_path(challenge_id=challenge_id, image_path=image_path, relative_path=relative_path)
        return {"ok": True, **geo.exif_report(path, sun=sun, lat=lat, lon=lon)}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_exif failed")
        return _error("geo_exif_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_scene_report(
    challenge_id: str = "",
    image_path: str = "",
    relative_path: str = "",
    prefix: str = "AICA",
    allow_network: bool = True,
    include_vlm: bool = True,
    include_reverse: bool = True,
    lat: float | None = None,
    lon: float | None = None,
) -> dict[str, Any]:
    """Run the full photo-geolocation triage: EXIF, OCR, VLM, reverse search.

    Full-image OCR defaults to English for speed; for a Khmer sign, crop it and
    call ``geo_ocr(..., langs="khm")`` (the Khmer model is much slower).
    Returns extracted sign text, coordinate-like strings/plus codes, optional
    VLM scene notes, optional reverse-image matches (when keys are configured),
    and formatted flag candidates. It never marks a candidate as verified.
    """
    try:
        path = _image_path(challenge_id=challenge_id, image_path=image_path, relative_path=relative_path)
        runtime = _runtime()
        return geo.scene_report(
            path,
            cache_dir=runtime.settings.cache_dir,
            prefix=prefix,
            allow_network=allow_network,
            include_vlm=include_vlm,
            include_reverse=include_reverse,
            lat=lat,
            lon=lon,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_scene_report failed")
        return _error("geo_scene_report_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_ocr(
    challenge_id: str = "",
    image_path: str = "",
    relative_path: str = "",
    langs: str = "eng+khm",
    psm: int = 6,
    rectify: list[float] | None = None,
    crop: list[int] | None = None,
    download_langs: bool = True,
    max_side: int = 2000,
    variant_limit: int = 0,
) -> dict[str, Any]:
    """OCR an image with Tesseract, including Khmer language-pack bootstrap.

    ``crop`` takes ``[left, top, width, height]`` in the EXIF-corrected image.
    ``rectify`` takes 8 values (x1,y1,x2,y2,x3,y3,x4,y4) for the sign corners in
    TL, TR, BR, BL order; it perspective-rectifies the crop before OCR. Results
    are ranked by Tesseract confidence.
    """
    try:
        path = _image_path(challenge_id=challenge_id, image_path=image_path, relative_path=relative_path)
        runtime = _runtime()
        return geo.ocr_image(
            path,
            cache_dir=runtime.settings.cache_dir,
            langs=langs,
            psm=psm,
            rectify=rectify,
            crop=crop,
            download_langs=download_langs,
            max_side=max_side,
            variant_limit=variant_limit,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_ocr failed")
        return _error("geo_ocr_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_reverse_image(
    challenge_id: str = "",
    image_path: str = "",
    relative_path: str = "",
    public_url: str = "",
    engines: list[str] | None = None,
) -> dict[str, Any]:
    """Reverse image search with configured Google Vision / Bing keys.

    Set ``GOOGLE_VISION_API_KEY`` (WEB_DETECTION) or ``BING_SEARCH_KEY``. With a
    ``public_url`` it also returns Lens/Yandex/TinEye links. Without keys it
    reports what is missing instead of pretending to search.
    """
    try:
        path = _image_path(challenge_id=challenge_id, image_path=image_path, relative_path=relative_path)
        runtime = _runtime()
        return geo.reverse_image_search(
            path,
            cache_dir=runtime.settings.cache_dir,
            public_url=public_url,
            engines=engines,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_reverse_image failed")
        return _error("geo_reverse_image_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_corridor_scan(
    lat: float,
    lon: float,
    radius_m: int = 3000,
    road_filter: str = "trunk|primary|secondary",
    water_filter: str = "canal|river|stream|ditch|drain",
    max_candidates: int = 25,
    voltage_filter: str = "",
) -> dict[str, Any]:
    """Find transmission towers on a road corridor next to a waterway.

    This is the map-side matcher for photos showing a pylon, a road, and a
    canal. It queries Overpass, ranks towers by distance to road/water/power
    line, and returns coordinates, OSM links, and Google Maps links. Use a city
    center and 3-8 km radius, then inspect the top candidates on satellite.
    For a large double-circuit lattice tower, set ``voltage_filter="230000"``;
    try ``"115000"`` if the tower is smaller.
    """
    try:
        runtime = _runtime()
        return geo.corridor_scan(
            lat,
            lon,
            cache_dir=runtime.settings.cache_dir,
            radius_m=radius_m,
            road_filter=road_filter,
            water_filter=water_filter,
            max_candidates=max_candidates,
            voltage_filter=voltage_filter,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_corridor_scan failed")
        return _error("geo_corridor_scan_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_tile_mosaic(
    south: float,
    north: float,
    west: float,
    east: float,
    zoom: int = 16,
    provider: str = "esri",
    out_path: str = "",
    markers: list[dict] | None = None,
    max_tiles: int = 400,
) -> dict[str, Any]:
    """Download and stitch a satellite/topographic mosaic with optional markers.

    ``markers`` is a list of ``{"lat":..., "lon":..., "label":"..."}``. Providers:
    esri (satellite, no key), osm, carto, opentopo. The tile budget is capped.
    """
    try:
        runtime = _runtime()
        output = _output_path(out_path, prefix="mosaic") if out_path else ""
        return geo.tile_mosaic(
            south,
            north,
            west,
            east,
            cache_dir=runtime.settings.cache_dir,
            zoom=zoom,
            provider=provider,
            out_path=output,
            markers=markers,
            max_tiles=max_tiles,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_tile_mosaic failed")
        return _error("geo_tile_mosaic_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_geocode(query: str, limit: int = 5, country: str = "") -> dict[str, Any]:
    """Forward-geocode a place name or address with Nominatim."""
    try:
        runtime = _runtime()
        return geo.geocode(query, cache_dir=runtime.settings.cache_dir, limit=limit, country=country)
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_geocode failed")
        return _error("geo_geocode_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_reverse_geocode(lat: float, lon: float, zoom: int = 18) -> dict[str, Any]:
    """Reverse-geocode a coordinate with Nominatim (address, road, district)."""
    try:
        runtime = _runtime()
        return geo.reverse_geocode(lat, lon, cache_dir=runtime.settings.cache_dir, zoom=zoom)
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_reverse_geocode failed")
        return _error("geo_reverse_geocode_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_pluscode(lat: float = 0.0, lon: float = 0.0, code: str = "", length: int = 11) -> dict[str, Any]:
    """Encode a coordinate as an Open Location Code, or decode a plus code.

    If ``code`` is provided it is decoded; otherwise ``lat``/``lon`` are encoded.
    """
    try:
        if code:
            return {"ok": True, **geo.pluscode_decode(code)}
        return {"ok": True, "code": geo.pluscode_encode(lat, lon, length=length), "lat": lat, "lon": lon}
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_pluscode failed")
        return _error("geo_pluscode_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_format_flag(lat: float, lon: float, prefix: str = "AICA", lat_dp: int = 4, lon_dp: int = 4) -> dict[str, Any]:
    """Format a coordinate in the challenge flag shape, rounded as requested."""
    try:
        return {"ok": True, **geo.format_geo_flag(lat, lon, prefix=prefix, lat_dp=lat_dp, lon_dp=lon_dp)}
    except Exception as exc:  # noqa: BLE001
        return _error("geo_format_flag_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_parse_flag(candidate: str) -> dict[str, Any]:
    """Parse and range-check a coordinate flag such as ``AICA{11.5000,104.8000}``."""
    return {"ok": True, **geo.parse_geo_flag(candidate)}


@mcp.tool()
def geo_streetview(
    lat: float,
    lon: float,
    heading: int = 0,
    fov: int = 80,
    pitch: int = 0,
    size: str = "640x640",
    out_path: str = "",
) -> dict[str, Any]:
    """Check Google Street View coverage and download the panorama image.

    Requires ``GOOGLE_MAPS_API_KEY`` with the Street View Static API enabled.
    """
    try:
        runtime = _runtime()
        output = _output_path(out_path, prefix="streetview") if out_path else ""
        return geo.streetview_lookup(
            lat,
            lon,
            cache_dir=runtime.settings.cache_dir,
            heading=heading,
            fov=fov,
            pitch=pitch,
            size=size,
            out_path=output,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_streetview failed")
        return _error("geo_streetview_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_mapillary(lat: float, lon: float, radius_m: int = 300, limit: int = 20) -> dict[str, Any]:
    """Find nearby Mapillary street-level images.

    Requires ``MAPILLARY_TOKEN``. Returns image ids, capture times, compass
    angles, coordinates, and 1024 px thumbnails.
    """
    try:
        runtime = _runtime()
        return geo.mapillary_lookup(
            lat,
            lon,
            cache_dir=runtime.settings.cache_dir,
            radius_m=radius_m,
            limit=limit,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_mapillary failed")
        return _error("geo_mapillary_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_vlm(
    challenge_id: str = "",
    image_path: str = "",
    relative_path: str = "",
    prompt: str = "",
) -> dict[str, Any]:
    """Describe a geolocation photo with a configured VLM (OpenAI-compatible or Ollama).

    The default prompt asks for country cues, language/script, signs, brands,
    plates, power lines, canals, terrain, and shadow direction. Without a key
    it returns ``configured: false`` and does not call a model.
    """
    try:
        path = _image_path(challenge_id=challenge_id, image_path=image_path, relative_path=relative_path)
        return geo.vlm_describe(path, prompt=prompt or geo.DEFAULT_VLM_PROMPT)
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_vlm failed")
        return _error("geo_vlm_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_osm_features(
    lat: float,
    lon: float,
    radius_m: int = 1000,
    tags: dict[str, str] | None = None,
    limit: int = 60,
) -> dict[str, Any]:
    """Fetch nearby OpenStreetMap features (POIs, roads, waterways, shops).

    ``tags`` is an OSM tag filter, e.g. ``{"amenity": "marketplace"}`` or
    ``{"power": "tower"}``.
    """
    try:
        runtime = _runtime()
        return geo.osm_features(
            lat,
            lon,
            cache_dir=runtime.settings.cache_dir,
            radius_m=radius_m,
            tags=tags,
            limit=limit,
        )
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_osm_features failed")
        return _error("geo_osm_features_failed", f"{type(exc).__name__}: {exc}")


@mcp.tool()
def geo_browser_pivot(
    mode: str,
    challenge_id: str = "",
    image_path: str = "",
    relative_path: str = "",
    lat: float = 0.0,
    lon: float = 0.0,
    heading: int = 0,
    out_path: str = "",
    headless: bool = False,
) -> dict[str, Any]:
    """Browser fallback for Google Lens/Yandex upload or Street View screenshots.

    This runs ``scripts/geo_browser.py`` with the system Playwright/Chromium
    under Xvfb. It is best-effort: Google/Yandex may show a captcha, and Street
    View coverage is sparse. The result explicitly reports ``captcha`` and
    ``has_pano``; prefer the key-based ``geo_reverse_image``/``geo_streetview``
    tools when keys are configured.
    """
    try:
        mode = (mode or "").strip().lower()
        if mode not in {"lens", "yandex", "streetview"}:
            return _error("invalid_mode", "mode must be lens, yandex, or streetview")
        runtime = _runtime()
        script = Path(__file__).resolve().parents[2] / "scripts" / "geo_browser.py"
        if not script.is_file():
            return _error("missing_script", f"browser helper not found: {script}")
        output = _output_path(out_path, challenge_id=challenge_id, prefix=f"{mode}") if out_path else (
            runtime.settings.cache_dir / f"{mode}_{int(__import__('time').time())}.png"
        )
        python_bin = shutil.which("python3") or "/usr/bin/python3"
        argv = [
            python_bin,
            str(script),
            "--mode",
            mode,
            "--out",
            str(output),
        ]
        if mode in {"lens", "yandex"}:
            path = _image_path(
                challenge_id=challenge_id,
                image_path=image_path,
                relative_path=relative_path,
            )
            argv += ["--image", str(path)]
        if mode == "streetview":
            argv += ["--lat", f"{lat:.7f}", "--lon", f"{lon:.7f}", "--heading", str(int(heading))]
        if headless:
            argv.append("--headless")
        if shutil.which("xvfb-run") and not headless:
            argv = ["xvfb-run", "-a", *argv]
        elif not headless:
            argv.append("--headless")
        proc = subprocess.run(argv, capture_output=True, timeout=150, check=False)
        stdout = proc.stdout.decode("utf-8", errors="replace").strip()
        payload: dict[str, Any] = {}
        for line in reversed(stdout.splitlines()):
            try:
                payload = json.loads(line)
                break
            except json.JSONDecodeError:
                continue
        if not payload:
            return {
                "ok": False,
                "error": "browser helper returned no JSON",
                "returncode": proc.returncode,
                "stdout": stdout[-3000:],
                "stderr": proc.stderr.decode("utf-8", errors="replace")[-3000:],
            }
        payload["returncode"] = proc.returncode
        return payload
    except Exception as exc:  # noqa: BLE001
        LOG.exception("geo_browser_pivot failed")
        return _error("geo_browser_pivot_failed", f"{type(exc).__name__}: {exc}")
