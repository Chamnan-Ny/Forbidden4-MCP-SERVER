"""Geolocation toolkit for image OSINT.

This module is intentionally dependency-light: Pillow and requests are the
only non-stdlib imports. Every network helper is opt-in, cached, retried, and
reports exactly which provider/key was used. It never fabricates a coordinate:
missing GPS, OCR, API keys, and panorama coverage are reported as such.

Capabilities
------------
* EXIF/Geotag extraction plus capture-time sun position (for shadow heading)
* Tesseract OCR with Khmer language-pack bootstrap and sign rectification
* Open Location Code (plus code) encode/decode and flag formatting/validation
* Nominatim geocoding/reverse geocoding
* Overpass corridor scans (transmission towers near roads near waterways)
* Esri/OSM tile mosaics with markers
* Google Street View / Mapillary lookup when keys are configured
* Google Vision / Bing reverse image search when keys are configured
* Optional OpenAI-compatible or Ollama VLM scene description
"""

from __future__ import annotations

import base64
import binascii
import hashlib
import io
import json
import math
import os
import re
import shutil
import subprocess
import threading
import time
import urllib.parse
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable

import requests
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

from .analyzer_sandbox import run_analyzer_command

try:  # pragma: no cover - optional at import time
    from openlocationcode import openlocationcode as _olc
except Exception:  # noqa: BLE001
    _olc = None

USER_AGENT = "ctf-hunter-mcp/0.3 (+geolocation; authorized CTF use)"
OSM_USER_AGENT = "ctf-hunter-mcp-geolocation/0.3 (authorized CTF use)"
DEFAULT_TIMEOUT = 30
NOMINATIM_MIN_INTERVAL = 1.1
MAX_TILES = 400
MAX_MOSAIC_PIXELS = 40_000_000

_OVERPASS_ENDPOINTS = (
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
    "https://maps.mail.ru/osm/tools/overpass/api/interpreter",
    "https://overpass.osm.ch/api/interpreter",
)

_TILE_PROVIDERS = {
    "esri": "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}",
    "osm": "https://tile.openstreetmap.org/{z}/{x}/{y}.png",
    "carto": "https://a.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}.png",
    "opentopo": "https://a.tile.opentopomap.org/{z}/{x}/{y}.png",
}

_NOMINATIM_LOCK = threading.Lock()
_LAST_NOMINATIM = 0.0
_CACHE_LOCK = threading.Lock()


def _env(*names: str) -> str:
    for name in names:
        value = os.environ.get(name, "").strip()
        if value:
            return value
    return ""


def _now_utc() -> datetime:
    return datetime.now(timezone.utc)


def _safe_float(value: Any) -> float | None:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if not math.isfinite(number):
        return None
    return number


def _round(value: float, places: int = 6) -> float:
    return float(f"{value:.{places}f}")


# ---------------------------------------------------------------------------
# HTTP cache
# ---------------------------------------------------------------------------


class Http:
    """Small cached HTTP client with retries and a clear user agent."""

    def __init__(self, cache_dir: Path, *, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": USER_AGENT})

    def _key(self, method: str, url: str, body: bytes = b"") -> str:
        digest = hashlib.sha256()
        digest.update(method.upper().encode())
        digest.update(b"\0")
        digest.update(url.encode())
        digest.update(b"\0")
        digest.update(body)
        return digest.hexdigest()

    def _read_cache(self, key: str, ttl: int) -> bytes | None:
        if ttl <= 0:
            return None
        path = self.cache_dir / f"{key}.bin"
        if not path.is_file():
            return None
        if ttl and time.time() - path.stat().st_mtime > ttl:
            return None
        try:
            return path.read_bytes()
        except OSError:
            return None

    def _write_cache(self, key: str, data: bytes) -> None:
        try:
            with _CACHE_LOCK:
                (self.cache_dir / f"{key}.bin").write_bytes(data)
        except OSError:
            pass

    def get_bytes(
        self,
        url: str,
        *,
        ttl: int = 86_400,
        headers: dict[str, str] | None = None,
        timeout: int | None = None,
        retries: int = 2,
    ) -> bytes:
        key = self._key("GET", url)
        cached = self._read_cache(key, ttl)
        if cached is not None:
            return cached
        last: Exception | None = None
        for attempt in range(retries + 1):
            try:
                response = self.session.get(url, headers=headers, timeout=timeout or self.timeout)
                response.raise_for_status()
                data = response.content
                self._write_cache(key, data)
                return data
            except Exception as exc:  # noqa: BLE001
                last = exc
                if attempt < retries:
                    time.sleep(min(4.0, 0.8 * (2**attempt)))
        raise RuntimeError(f"GET failed: {url}: {last}")

    def get_json(
        self,
        url: str,
        *,
        ttl: int = 86_400,
        headers: dict[str, str] | None = None,
        timeout: int | None = None,
        retries: int = 2,
    ) -> Any:
        return json.loads(self.get_bytes(url, ttl=ttl, headers=headers, timeout=timeout, retries=retries))

    def post_form(
        self,
        url: str,
        data: dict[str, str],
        *,
        ttl: int = 3_600,
        timeout: int | None = None,
        retries: int = 2,
    ) -> Any:
        body = "&".join(f"{requests.utils.quote(k)}={requests.utils.quote(v)}" for k, v in data.items())
        key = self._key("POST", url, body.encode())
        cached = self._read_cache(key, ttl)
        if cached is not None:
            return json.loads(cached)
        last: Exception | None = None
        for attempt in range(retries + 1):
            try:
                response = self.session.post(
                    url,
                    data=data,
                    headers={"User-Agent": OSM_USER_AGENT, "Content-Type": "application/x-www-form-urlencoded"},
                    timeout=timeout or self.timeout,
                )
                response.raise_for_status()
                payload = response.json()
                self._write_cache(key, response.content)
                return payload
            except Exception as exc:  # noqa: BLE001
                last = exc
                if attempt < retries:
                    time.sleep(min(5.0, 1.0 * (2**attempt)))
        raise RuntimeError(f"POST failed: {url}: {last}")


def _http(cache_dir: Path) -> Http:
    return Http(cache_dir)


# ---------------------------------------------------------------------------
# Geo math
# ---------------------------------------------------------------------------


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius = 6_371_008.8
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    return 2 * radius * math.atan2(math.sqrt(a), math.sqrt(max(0.0, 1 - a)))


def _local_xy(lat: float, lon: float, origin_lat: float, origin_lon: float) -> tuple[float, float]:
    x = math.radians(lon - origin_lon) * 6_371_008.8 * math.cos(math.radians(origin_lat))
    y = math.radians(lat - origin_lat) * 6_371_008.8
    return x, y


def _point_segment_distance_m(
    lat: float,
    lon: float,
    a: tuple[float, float],
    b: tuple[float, float],
) -> float:
    ax, ay = _local_xy(*a, lat, lon)
    bx, by = _local_xy(*b, lat, lon)
    if ax == bx and ay == by:
        return math.hypot(ax, ay)
    t = -(ax * (bx - ax) + ay * (by - ay)) / ((bx - ax) ** 2 + (by - ay) ** 2)
    t = max(0.0, min(1.0, t))
    px, py = ax + t * (bx - ax), ay + t * (by - ay)
    return math.hypot(px, py)


def _polyline_distance_m(lat: float, lon: float, geometry: list[dict]) -> float:
    points = [(float(p["lat"]), float(p["lon"])) for p in geometry if "lat" in p and "lon" in p]
    if not points:
        return math.inf
    if len(points) == 1:
        return haversine_m(lat, lon, points[0][0], points[0][1])
    return min(
        _point_segment_distance_m(lat, lon, points[idx], points[idx + 1])
        for idx in range(len(points) - 1)
    )


def _bbox_around(lat: float, lon: float, radius_m: float) -> dict[str, float]:
    dlat = radius_m / 111_320.0
    dlon = radius_m / (111_320.0 * max(0.05, math.cos(math.radians(lat))))
    return {
        "south": lat - dlat,
        "north": lat + dlat,
        "west": lon - dlon,
        "east": lon + dlon,
    }


# ---------------------------------------------------------------------------
# Sun position
# ---------------------------------------------------------------------------


def solar_position(lat: float, lon: float, when: datetime) -> dict[str, float]:
    """NOAA-style solar azimuth/elevation for a UTC-aware datetime."""
    if when.tzinfo is None:
        when = when.replace(tzinfo=timezone.utc)
    when = when.astimezone(timezone.utc)
    day = when.timetuple().tm_yday
    hour = when.hour + when.minute / 60 + when.second / 3600
    gamma = 2 * math.pi / 365.0 * (day - 1 + (hour - 12) / 24)
    eqtime = 229.18 * (
        0.000075
        + 0.001868 * math.cos(gamma)
        - 0.032077 * math.sin(gamma)
        - 0.014615 * math.cos(2 * gamma)
        - 0.040849 * math.sin(2 * gamma)
    )
    decl = (
        0.006918
        - 0.399912 * math.cos(gamma)
        + 0.070257 * math.sin(gamma)
        - 0.006758 * math.cos(2 * gamma)
        + 0.000907 * math.sin(2 * gamma)
        - 0.002697 * math.cos(3 * gamma)
        + 0.00148 * math.sin(3 * gamma)
    )
    time_offset = eqtime + 4 * lon
    tst = hour * 60 + time_offset
    ha = math.radians((tst / 4) - 180)
    lat_r = math.radians(lat)
    cos_zen = (
        math.sin(lat_r) * math.sin(decl)
        + math.cos(lat_r) * math.cos(decl) * math.cos(ha)
    )
    cos_zen = max(-1.0, min(1.0, cos_zen))
    zenith = math.acos(cos_zen)
    elevation = 90.0 - math.degrees(zenith)
    azimuth = math.degrees(
        math.atan2(
            math.sin(ha),
            math.cos(ha) * math.sin(lat_r) - math.tan(decl) * math.cos(lat_r),
        )
    ) + 180.0
    azimuth %= 360.0
    shadow_heading = (azimuth + 180.0) % 360.0
    return {
        "azimuth_deg": round(azimuth, 3),
        "elevation_deg": round(elevation, 3),
        "shadow_heading_deg": round(shadow_heading, 3),
        "solar_declination_deg": round(math.degrees(decl), 3),
        "equation_of_time_min": round(eqtime, 3),
    }


# ---------------------------------------------------------------------------
# EXIF
# ---------------------------------------------------------------------------


def _exiftool_json(path: Path) -> dict[str, Any]:
    if not shutil.which("exiftool"):
        return {}
    result = run_analyzer_command(
        ["exiftool", "-j", "-n", str(path)], timeout=30, text=True
    )
    if result["returncode"] != 0:
        return {}
    try:
        payload = json.loads(str(result.get("stdout") or ""))
        return payload[0] if payload else {}
    except (ValueError, IndexError, TypeError):
        return {}


def _dt_from_exif(raw_date: str, raw_offset: str = "") -> datetime | None:
    text = (raw_date or "").strip()
    if not text:
        return None
    normalized = text.replace(":", "-", 2).replace(" ", "T", 1)
    try:
        dt = datetime.fromisoformat(normalized)
    except ValueError:
        return None
    offset = (raw_offset or "").strip()
    if offset and dt.tzinfo is None:
        match = re.fullmatch(r"([+-])(\d{2}):?(\d{2})", offset)
        if match:
            sign = 1 if match.group(1) == "+" else -1
            delta = timedelta(hours=int(match.group(2)), minutes=int(match.group(3)))
            dt = dt.replace(tzinfo=timezone(sign * delta))
    return dt


def _decode_user_comment(raw: Any) -> str:
    """Decode ASCII/base64 EXIF UserComment payloads conservatively."""
    if not isinstance(raw, str) or not raw.strip():
        return ""
    value = raw.strip()
    if value.startswith("ASCII"):
        value = value[5:].lstrip("\x00")
    # ExifTool often renders the raw UserComment bytes as base64 when they are
    # not plain ASCII (for example ``Wk9ORTpSSzc=`` -> ``ZONE:RK7``).
    candidate = value.strip()
    if re.fullmatch(r"[A-Za-z0-9+/]{4,}={0,2}", candidate):
        try:
            decoded = base64.b64decode(
                candidate + "=" * (-len(candidate) % 4), validate=True
            ).decode("utf-8", errors="ignore")
            if decoded and sum(char.isprintable() for char in decoded) / len(decoded) >= 0.85:
                return decoded
        except (ValueError, binascii.Error):
            pass
    if sum(char.isprintable() for char in value) / max(1, len(value)) >= 0.85:
        return value
    return ""


def _gps_from_exiftool(tags: dict[str, Any]) -> dict[str, Any] | None:
    lat = _safe_float(tags.get("GPSLatitude"))
    lon = _safe_float(tags.get("GPSLongitude"))
    if lat is None or lon is None:
        return None
    lat_ref = str(tags.get("GPSLatitudeRef") or "N").upper()
    lon_ref = str(tags.get("GPSLongitudeRef") or "E").upper()
    if lat_ref.startswith("S"):
        lat = -abs(lat)
    if lon_ref.startswith("W"):
        lon = -abs(lon)
    return {
        "lat": _round(lat, 8),
        "lon": _round(lon, 8),
        "altitude_m": _safe_float(tags.get("GPSAltitude")),
        "img_direction_deg": _safe_float(tags.get("GPSImgDirection")),
        "position": tags.get("GPSPosition") or "",
    }


def exif_report(
    image_path: str | Path,
    *,
    sun: bool = True,
    lat: float | None = None,
    lon: float | None = None,
) -> dict[str, Any]:
    path = Path(image_path)
    tags = _exiftool_json(path)
    gps = _gps_from_exiftool(tags)
    timestamp = _dt_from_exif(
        str(tags.get("DateTimeOriginal") or tags.get("CreateDate") or tags.get("ModifyDate") or ""),
        str(tags.get("OffsetTimeOriginal") or tags.get("OffsetTime") or ""),
    )
    report: dict[str, Any] = {
        "ok": path.is_file(),
        "path": str(path),
        "name": path.name,
        "size": path.stat().st_size if path.is_file() else 0,
        "make": tags.get("Make", ""),
        "model": tags.get("Model", ""),
        "software": tags.get("Software", ""),
        "lens": tags.get("LensModel", ""),
        "focal_length_mm": tags.get("FocalLength"),
        "focal_length_35mm": tags.get("FocalLengthIn35mmFormat"),
        "digital_zoom_ratio": tags.get("DigitalZoomRatio"),
        "field_of_view_deg": tags.get("FieldOfView"),
        "orientation": tags.get("Orientation"),
        "width": tags.get("ImageWidth") or tags.get("ExifImageWidth"),
        "height": tags.get("ImageHeight") or tags.get("ExifImageHeight"),
        "timestamp": timestamp.isoformat() if timestamp else "",
        "timestamp_offset": tags.get("OffsetTimeOriginal") or tags.get("OffsetTime") or "",
        "user_comment": str(tags.get("UserComment") or tags.get("Comment") or ""),
        "user_comment_decoded": _decode_user_comment(
            tags.get("UserComment") or tags.get("Comment")
        ),
        "gps": gps,
        "raw_subset": {
            key: tags[key]
            for key in (
                "Make",
                "Model",
                "Software",
                "DateTimeOriginal",
                "OffsetTimeOriginal",
                "UserComment",
                "Comment",
                "GPSLatitude",
                "GPSLongitude",
                "GPSAltitude",
                "GPSImgDirection",
                "DigitalZoomRatio",
                "FocalLengthIn35mmFormat",
                "FieldOfView",
                "ImageUniqueID",
                "MCCData",
            )
            if key in tags
        },
    }
    if not tags:
        try:
            with Image.open(path) as img:
                report["width"], report["height"] = img.size
                report["format"] = img.format
        except Exception:  # noqa: BLE001
            pass
    if sun and timestamp and gps:
        report["sun"] = solar_position(gps["lat"], gps["lon"], timestamp)
    elif sun and timestamp and lat is not None and lon is not None:
        report["sun"] = solar_position(float(lat), float(lon), timestamp)
    elif sun and timestamp:
        report["sun"] = {"note": "GPS is missing; pass lat/lon or EXIF GPS to compute the sun."}
    return report


# ---------------------------------------------------------------------------
# Plus codes and flag coordinates
# ---------------------------------------------------------------------------


def pluscode_encode(lat: float, lon: float, length: int = 11) -> str:
    if _olc is None:
        raise RuntimeError("openlocationcode is not installed")
    return _olc.encode(lat, lon, max(2, min(15, int(length))))


def pluscode_decode(code: str) -> dict[str, float]:
    if _olc is None:
        raise RuntimeError("openlocationcode is not installed")
    area = _olc.decode(code.strip().upper())
    return {
        "lat": _round(area.latitudeCenter, 7),
        "lon": _round(area.longitudeCenter, 7),
        "lat_lo": _round(area.latitudeLo, 7),
        "lat_hi": _round(area.latitudeHi, 7),
        "lon_lo": _round(area.longitudeLo, 7),
        "lon_hi": _round(area.longitudeHi, 7),
        "code_length": area.codeLength,
    }


_GEO_FLAG_RE = re.compile(
    r"(?P<prefix>[A-Za-z][A-Za-z0-9_]{1,31})\s*\{\s*"
    r"(?P<lat>-?\d{1,3}(?:\.\d+)?)\s*,\s*"
    r"(?P<lon>-?\d{1,3}(?:\.\d+)?)\s*\}",
)


def format_geo_flag(
    lat: float,
    lon: float,
    *,
    prefix: str = "AICA",
    lat_dp: int = 4,
    lon_dp: int = 4,
) -> dict[str, Any]:
    lat = 0.0 if abs(lat) < 10 ** (-(lat_dp + 2)) else lat
    lon = 0.0 if abs(lon) < 10 ** (-(lon_dp + 2)) else lon
    lat_s = f"{lat:.{lat_dp}f}"
    lon_s = f"{lon:.{lon_dp}f}"
    value = f"{prefix}{{{lat_s},{lon_s}}}"
    return {
        "ok": -90 <= lat <= 90 and -180 <= lon <= 180,
        "value": value,
        "lat": float(lat_s),
        "lon": float(lon_s),
        "lat_dp": lat_dp,
        "lon_dp": lon_dp,
        "precision_m": {
            "lat": 111_320.0 / (10**lat_dp),
            "lon": 111_320.0 * math.cos(math.radians(lat)) / (10**lon_dp),
        },
    }


def parse_geo_flag(text: str) -> dict[str, Any]:
    match = _GEO_FLAG_RE.search(text or "")
    if not match:
        return {"ok": False, "error": "no coordinate flag found"}
    lat = float(match.group("lat"))
    lon = float(match.group("lon"))
    lat_decimals = len(match.group("lat").split(".")[1]) if "." in match.group("lat") else 0
    lon_decimals = len(match.group("lon").split(".")[1]) if "." in match.group("lon") else 0
    return {
        "ok": -90 <= lat <= 90 and -180 <= lon <= 180,
        "prefix": match.group("prefix"),
        "lat": lat,
        "lon": lon,
        "lat_decimals": lat_decimals,
        "lon_decimals": lon_decimals,
        "value": match.group(0),
        "errors": []
        if -90 <= lat <= 90 and -180 <= lon <= 180
        else ["coordinate out of range"],
    }


def dms_to_decimal(degrees: float, minutes: float, seconds: float, ref: str = "") -> float:
    value = abs(degrees) + abs(minutes) / 60.0 + abs(seconds) / 3600.0
    if ref and ref.upper().startswith(("S", "W")):
        value = -value
    return value


def decimal_to_dms(value: float, is_lat: bool = True) -> str:
    hemi = ("N" if value >= 0 else "S") if is_lat else ("E" if value >= 0 else "W")
    value = abs(value)
    degrees = int(value)
    minutes_float = (value - degrees) * 60
    minutes = int(minutes_float)
    seconds = (minutes_float - minutes) * 60
    return f"{degrees}°{minutes}'{seconds:.2f}\"{hemi}"


# ---------------------------------------------------------------------------
# Nominatim
# ---------------------------------------------------------------------------


def _nominatim_wait() -> None:
    global _LAST_NOMINATIM
    with _NOMINATIM_LOCK:
        delta = time.monotonic() - _LAST_NOMINATIM
        if delta < NOMINATIM_MIN_INTERVAL:
            time.sleep(NOMINATIM_MIN_INTERVAL - delta)
        _LAST_NOMINATIM = time.monotonic()


def geocode(query: str, *, cache_dir: Path, limit: int = 5, country: str = "") -> dict[str, Any]:
    cache_dir = Path(cache_dir)
    params = {"q": query, "format": "jsonv2", "limit": max(1, min(10, int(limit))), "addressdetails": 1}
    if country:
        params["countrycodes"] = country.lower()
    url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(params)
    _nominatim_wait()
    payload = _http(cache_dir).get_json(url, ttl=86_400, headers={"User-Agent": OSM_USER_AGENT})
    return {"ok": True, "query": query, "results": payload}


def reverse_geocode(lat: float, lon: float, *, cache_dir: Path, zoom: int = 18) -> dict[str, Any]:
    cache_dir = Path(cache_dir)
    params = {"lat": f"{lat:.7f}", "lon": f"{lon:.7f}", "format": "jsonv2", "zoom": max(0, min(18, int(zoom)))}
    url = "https://nominatim.openstreetmap.org/reverse?" + urllib.parse.urlencode(params)
    _nominatim_wait()
    payload = _http(cache_dir).get_json(url, ttl=86_400, headers={"User-Agent": OSM_USER_AGENT})
    return {"ok": True, "lat": lat, "lon": lon, "result": payload}


# ---------------------------------------------------------------------------
# Overpass
# ---------------------------------------------------------------------------


def overpass(query: str, *, cache_dir: Path, ttl: int = 3_600, timeout: int = 60) -> dict[str, Any]:
    cache_dir = Path(cache_dir)
    data = {"data": query}
    errors: list[str] = []
    for endpoint in _OVERPASS_ENDPOINTS:
        try:
            payload = _http(cache_dir).post_form(
                endpoint,
                data,
                ttl=ttl,
                timeout=timeout,
                retries=1,
            )
            return {"ok": True, "endpoint": endpoint, "query": query, "elements": payload.get("elements", [])}
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{endpoint}: {type(exc).__name__}: {exc}")
    return {"ok": False, "query": query, "errors": errors, "elements": []}


def _clean_filter(value: str, default: str) -> str:
    value = (value or default).strip()
    if not re.fullmatch(r"[A-Za-z0-9_|^$.*+\-\[\]]+", value):
        return default
    return value


def corridor_scan(
    lat: float,
    lon: float,
    *,
    cache_dir: Path,
    radius_m: int = 3_000,
    road_filter: str = "trunk|primary|secondary",
    water_filter: str = "canal|river|stream|ditch|drain",
    max_candidates: int = 25,
    include_boundaries: bool = True,
    voltage_filter: str = "",
) -> dict[str, Any]:
    """Rank transmission towers that sit on a road corridor next to a waterway.

    This is the core scene-matcher for photos that show a pylon, a road, and a
    canal. It returns only map-grounded candidates with distances and evidence.
    """
    cache_dir = Path(cache_dir)
    radius_m = max(200, min(15_000, int(radius_m)))
    road_filter = _clean_filter(road_filter, "trunk|primary|secondary")
    water_filter = _clean_filter(water_filter, "canal|river|stream|ditch|drain")
    bbox = _bbox_around(lat, lon, radius_m)
    parts = [
        f'node["power"="tower"](around:{radius_m},{lat:.6f},{lon:.6f});',
        f'way["power"="line"](around:{radius_m},{lat:.6f},{lon:.6f});',
        f'way["highway"~"^({road_filter})$"](around:{radius_m},{lat:.6f},{lon:.6f});',
        f'way["waterway"~"^({water_filter})$"](around:{radius_m},{lat:.6f},{lon:.6f});',
        f'way["natural"="water"](around:{radius_m},{lat:.6f},{lon:.6f});',
        f'way["water"~"^(canal|reservoir|pond|lake)$"](around:{radius_m},{lat:.6f},{lon:.6f});',
    ]
    if include_boundaries:
        parts.append(f'way["boundary"="administrative"](around:{radius_m},{lat:.6f},{lon:.6f});')
    query = "[out:json][timeout:60];(" + "".join(parts) + ");out geom tags;"
    response = overpass(query, cache_dir=cache_dir, ttl=3_600, timeout=90)
    if not response.get("ok"):
        return {
            "ok": False,
            "error": "all Overpass endpoints failed",
            "errors": response.get("errors", []),
            "query": query,
        }
    elements = response.get("elements", [])
    towers: list[dict] = []
    lines: list[dict] = []
    roads: list[dict] = []
    waters: list[dict] = []
    boundaries: list[dict] = []
    for element in elements:
        tags = element.get("tags", {})
        geometry = element.get("geometry") or []
        if element.get("type") == "node" and tags.get("power") == "tower":
            towers.append(element)
        elif tags.get("power") == "line":
            lines.append(element)
        elif tags.get("highway"):
            roads.append(element)
        elif tags.get("waterway") or tags.get("natural") == "water" or tags.get("water"):
            waters.append(element)
        elif tags.get("boundary") == "administrative":
            boundaries.append(element)
    candidates: list[dict] = []
    for tower in towers:
        tlat, tlon = _safe_float(tower.get("lat")), _safe_float(tower.get("lon"))
        if tlat is None or tlon is None:
            continue
        nearest_road = None
        for road in roads:
            geometry = road.get("geometry") or []
            if len(geometry) < 2:
                continue
            distance = _polyline_distance_m(tlat, tlon, geometry)
            if nearest_road is None or distance < nearest_road[0]:
                nearest_road = (distance, road)
        nearest_water = None
        for water in waters:
            geometry = water.get("geometry") or []
            if len(geometry) < 2:
                continue
            distance = _polyline_distance_m(tlat, tlon, geometry)
            if nearest_water is None or distance < nearest_water[0]:
                nearest_water = (distance, water)
        nearest_line = math.inf
        for line in lines:
            geometry = line.get("geometry") or []
            if len(geometry) < 2:
                continue
            nearest_line = min(nearest_line, _polyline_distance_m(tlat, tlon, geometry))
        road_dist = nearest_road[0] if nearest_road else math.inf
        water_dist = nearest_water[0] if nearest_water else math.inf
        if road_dist > 250 or water_dist > 500:
            continue
        score = 0.0
        score += 40 if road_dist <= 80 else 22 if road_dist <= 200 else 8
        score += 30 if water_dist <= 120 else 16 if water_dist <= 300 else 5
        score += 18 if nearest_line <= 60 else 8 if nearest_line <= 200 else 0
        road_tags = nearest_road[1].get("tags", {}) if nearest_road else {}
        water_tags = nearest_water[1].get("tags", {}) if nearest_water else {}
        line_tags = {}
        if lines:
            closest_line = min(
                lines,
                key=lambda item: _polyline_distance_m(tlat, tlon, item.get("geometry") or []),
            )
            line_tags = closest_line.get("tags", {})
        if voltage_filter and voltage_filter not in str(line_tags.get("voltage") or ""):
            continue
        if road_tags.get("ref") in {"4", "2", "3", "5", "1", "6", "7"}:
            score += 4
        if road_tags.get("highway") == "primary":
            score += 4
        voltage = str(line_tags.get("voltage") or "")
        if "230000" in voltage:
            score += 15
        elif "115000" in voltage:
            score += 5
        water_kind = water_tags.get("waterway") or water_tags.get("water") or water_tags.get("natural") or ""
        if water_kind in {"canal", "river", "reservoir"}:
            score += 4
        candidate = {
            "lat": _round(tlat, 7),
            "lon": _round(tlon, 7),
            "score": round(score, 1),
            "tower_id": tower.get("id"),
            "road_distance_m": round(road_dist, 1) if math.isfinite(road_dist) else None,
            "road_name": road_tags.get("name", ""),
            "road_ref": road_tags.get("ref", ""),
            "road_highway": road_tags.get("highway", ""),
            "water_distance_m": round(water_dist, 1) if math.isfinite(water_dist) else None,
            "water_name": water_tags.get("name", ""),
            "water_type": water_tags.get("waterway")
            or water_tags.get("water")
            or water_tags.get("natural", ""),
            "power_line_distance_m": round(nearest_line, 1) if math.isfinite(nearest_line) else None,
            "voltage": line_tags.get("voltage", ""),
            "osm_url": f"https://www.openstreetmap.org/node/{tower.get('id')}",
            "google_maps_url": f"https://www.google.com/maps/@{tlat:.6f},{tlon:.6f},18z",
        }
        candidates.append(candidate)
    candidates.sort(key=lambda item: item["score"], reverse=True)
    candidates = candidates[: max(1, min(200, int(max_candidates)))]
    return {
        "ok": True,
        "center": {"lat": lat, "lon": lon},
        "radius_m": radius_m,
        "bbox": bbox,
        "counts": {
            "towers": len(towers),
            "power_lines": len(lines),
            "roads": len(roads),
            "waterways": len(waters),
            "boundaries": len(boundaries),
        },
        "candidates": candidates,
        "query": query,
    }


def osm_features(
    lat: float,
    lon: float,
    *,
    cache_dir: Path,
    radius_m: int = 1_000,
    tags: dict[str, str] | None = None,
    limit: int = 60,
) -> dict[str, Any]:
    """Fetch nearby OSM features for a coordinate (POIs, roads, waterways)."""
    cache_dir = Path(cache_dir)
    radius_m = max(50, min(10_000, int(radius_m)))
    tag_filter = ""
    for key, value in (tags or {}).items():
        if re.fullmatch(r"[A-Za-z0-9_:]", key) and re.fullmatch(r"[A-Za-z0-9_|^$.*+\-]+", value):
            tag_filter += f'["{key}"~"^({value})$"]'
    query = (
        f"[out:json][timeout:60];"
        f'(node(around:{radius_m},{lat:.6f},{lon:.6f}){tag_filter};'
        f'way(around:{radius_m},{lat:.6f},{lon:.6f}){tag_filter};);'
        "out center tags;"
    )
    response = overpass(query, cache_dir=cache_dir, ttl=3_600, timeout=60)
    if not response.get("ok"):
        return response
    features = []
    for element in response.get("elements", [])[: max(1, min(500, int(limit)))]:
        center = element.get("center") or {}
        features.append(
            {
                "type": element.get("type"),
                "id": element.get("id"),
                "lat": center.get("lat", element.get("lat")),
                "lon": center.get("lon", element.get("lon")),
                "tags": element.get("tags", {}),
            }
        )
    return {"ok": True, "count": len(features), "features": features}


# ---------------------------------------------------------------------------
# Tile mosaics
# ---------------------------------------------------------------------------


def _deg2num(lat: float, lon: float, zoom: int) -> tuple[float, float]:
    n = 2**zoom
    x = (lon + 180.0) / 360.0 * n
    y = (1.0 - math.log(math.tan(math.radians(lat)) + 1.0 / math.cos(math.radians(lat))) / math.pi) / 2.0 * n
    return x, y


def _num2deg(x: float, y: float, zoom: int) -> tuple[float, float]:
    n = 2**zoom
    lon = x / n * 360.0 - 180.0
    lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / n))))
    return lat, lon


def tile_mosaic(
    south: float,
    north: float,
    west: float,
    east: float,
    *,
    cache_dir: Path,
    zoom: int = 16,
    provider: str = "esri",
    out_path: str | Path = "",
    markers: list[dict] | None = None,
    max_tiles: int = MAX_TILES,
) -> dict[str, Any]:
    cache_dir = Path(cache_dir)
    if south >= north or west >= east:
        return {"ok": False, "error": "invalid bbox: south<north and west<east are required"}
    if provider not in _TILE_PROVIDERS:
        return {"ok": False, "error": f"unknown provider: {provider}", "providers": sorted(_TILE_PROVIDERS)}
    zoom = max(1, min(19, int(zoom)))
    x0, y0 = _deg2num(north, west, zoom)
    x1, y1 = _deg2num(south, east, zoom)
    tx0, ty0, tx1, ty1 = int(x0), int(y0), int(x1), int(y1)
    width_tiles = tx1 - tx0 + 1
    height_tiles = ty1 - ty0 + 1
    if width_tiles * height_tiles > max_tiles:
        return {
            "ok": False,
            "error": f"tile budget exceeded: {width_tiles * height_tiles} > {max_tiles}",
            "hint": "reduce the bbox or the zoom",
        }
    if width_tiles * height_tiles * 256 * 256 > MAX_MOSAIC_PIXELS:
        return {"ok": False, "error": "mosaic pixel budget exceeded"}
    image = Image.new("RGB", (width_tiles * 256, height_tiles * 256), (238, 238, 238))
    client = _http(cache_dir / "tiles")
    failed = 0
    for tile_x in range(tx0, tx1 + 1):
        for tile_y in range(ty0, ty1 + 1):
            url = _TILE_PROVIDERS[provider].format(z=zoom, x=tile_x, y=tile_y)
            try:
                data = client.get_bytes(
                    url,
                    ttl=7 * 86_400,
                    headers={"User-Agent": OSM_USER_AGENT if provider == "osm" else USER_AGENT},
                    retries=1,
                )
                tile = Image.open(io.BytesIO(data)).convert("RGB")
                image.paste(tile, ((tile_x - tx0) * 256, (tile_y - ty0) * 256))
            except Exception:  # noqa: BLE001
                failed += 1
    draw = ImageDraw.Draw(image)
    try:
        font = ImageFont.load_default()
    except Exception:  # noqa: BLE001
        font = None
    for marker in markers or []:
        mlat, mlon = _safe_float(marker.get("lat")), _safe_float(marker.get("lon"))
        if mlat is None or mlon is None:
            continue
        mx, my = _deg2num(mlat, mlon, zoom)
        px = (mx - tx0) * 256
        py = (my - ty0) * 256
        radius = 7
        draw.ellipse([px - radius, py - radius, px + radius, py + radius], fill=(220, 30, 30), outline=(255, 255, 255))
        label = str(marker.get("label") or "")[:40]
        if label:
            box = draw.textbbox((0, 0), label, font=font) if font else (0, 0, len(label) * 6, 10)
            draw.rectangle([px + 9, py - 8, px + 13 + box[2], py + 8], fill=(255, 255, 255))
            draw.text((px + 11, py - 7), label, fill=(20, 20, 20), font=font)
    output = Path(out_path).expanduser() if out_path else cache_dir / "mosaics" / f"mosaic_{zoom}_{int(time.time())}.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    if output.suffix.lower() in {".jpg", ".jpeg"}:
        image.convert("RGB").save(output, quality=90)
    else:
        image.save(output)
    return {
        "ok": True,
        "provider": provider,
        "zoom": zoom,
        "bbox": {"south": south, "north": north, "west": west, "east": east},
        "tiles": {"x": [tx0, tx1], "y": [ty0, ty1], "count": width_tiles * height_tiles, "failed": failed},
        "size": list(image.size),
        "path": str(output),
        "attribution": {
            "esri": "Esri World Imagery",
            "osm": "OpenStreetMap contributors",
            "carto": "CARTO / OpenStreetMap contributors",
            "opentopo": "OpenTopoMap / OpenStreetMap contributors",
        }.get(provider, provider),
    }


# ---------------------------------------------------------------------------
# OCR
# ---------------------------------------------------------------------------


_TESSERACT_LOCK = threading.Lock()


def _tessdata_dir(cache_dir: Path, langs: str, *, download: bool) -> tuple[Path, str]:
    cache_dir = Path(cache_dir)
    target = cache_dir / "tessdata"
    target.mkdir(parents=True, exist_ok=True)
    system_candidates = [
        Path("/usr/share/tesseract-ocr/5/tessdata"),
        Path("/usr/share/tesseract-ocr/4.00/tessdata"),
        Path("/usr/share/tessdata"),
    ]
    for name in ("eng", "osd"):
        destination = target / f"{name}.traineddata"
        if destination.is_file():
            continue
        for source_dir in system_candidates:
            source = source_dir / f"{name}.traineddata"
            if source.is_file():
                try:
                    shutil.copy2(source, destination)
                except OSError:
                    pass
                break
    available = {path.stem for path in target.glob("*.traineddata")}
    requested = [item for item in re.split(r"[+,]", langs or "eng") if item]
    usable = [item for item in requested if item in available]
    if download:
        for item in requested:
            if item in available:
                continue
            url = f"https://github.com/tesseract-ocr/tessdata_best/raw/main/{item}.traineddata"
            try:
                data = _http(cache_dir / "tessdata-downloads").get_bytes(url, ttl=30 * 86_400, retries=1)
                (target / f"{item}.traineddata").write_bytes(data)
                available.add(item)
                usable.append(item)
            except Exception:  # noqa: BLE001
                continue
    if not usable:
        usable = ["eng"]
    return target, "+".join(dict.fromkeys(usable))


def rectify_image(image: Image.Image, points: Iterable[float], out_size: tuple[int, int] | None = None) -> Image.Image:
    """Rectify a quadrilateral (TL, TR, BR, BL) into a front-facing image."""
    values = [float(item) for item in points]
    if len(values) != 8:
        raise ValueError("points must contain 8 values: x1,y1,x2,y2,x3,y3,x4,y4")
    x1, y1, x2, y2, x3, y3, x4, y4 = values
    width = out_size[0] if out_size else int(max(math.dist((x1, y1), (x2, y2)), math.dist((x4, y4), (x3, y3))))
    height = out_size[1] if out_size else int(max(math.dist((x1, y1), (x4, y4)), math.dist((x2, y2), (x3, y3))))
    width, height = max(32, width), max(32, height)
    # PIL expects upper-left, lower-left, lower-right, upper-right.
    data = (x1, y1, x4, y4, x3, y3, x2, y2)
    return image.transform((width, height), Image.QUAD, data, resample=Image.BICUBIC)


def _ocr_variants(image: Image.Image, *, max_side: int = 2000) -> list[tuple[str, Image.Image]]:
    base = ImageOps.exif_transpose(image).convert("RGB")
    if max(base.size) > max_side:
        base.thumbnail((max_side, max_side), Image.LANCZOS)
    gray = ImageOps.grayscale(base)
    scales = [2, 4] if max(gray.size) <= 900 else [2]
    variants: list[tuple[str, Image.Image]] = []
    for scale in scales:
        if max(gray.size) * scale > 4000:
            continue
        resized = gray.resize((gray.width * scale, gray.height * scale), Image.LANCZOS)
        sharp = resized.filter(ImageFilter.UnsharpMask(radius=2, percent=180, threshold=3))
        variants.append((f"gray_x{scale}", sharp))
        variants.append((f"autocontrast_x{scale}", ImageOps.autocontrast(sharp)))
        for threshold in (150, 185):
            variants.append((f"threshold_{threshold}_x{scale}", sharp.point(lambda p, t=threshold: 255 if p > t else 0)))
    return variants[:4]


def _parse_tesseract_tsv(text: str) -> tuple[str, float]:
    lines: dict[tuple[str, str, str, str], list[tuple[int, str, float]]] = {}
    for raw in text.splitlines()[1:]:
        parts = raw.split("\t")
        if len(parts) < 12 or parts[0] != "5":
            continue
        key = (parts[1], parts[2], parts[3], parts[4])
        try:
            conf = float(parts[10])
        except ValueError:
            conf = -1.0
        word = parts[11].strip()
        if word:
            lines.setdefault(key, []).append((int(parts[6]), word, conf))
    rendered = []
    confidences = []
    for key in sorted(lines):
        words = sorted(lines[key], key=lambda item: item[0])
        rendered.append(" ".join(word for _, word, _ in words))
        confidences.extend(conf for _, _, conf in words if conf >= 0)
    text_out = "\n".join(rendered).strip()
    confidence = sum(confidences) / len(confidences) if confidences else 0.0
    return text_out, confidence


def ocr_image(
    image_path: str | Path,
    *,
    cache_dir: Path,
    langs: str = "eng+khm",
    psm: int = 6,
    rectify: Iterable[float] | None = None,
    crop: Iterable[int] | None = None,
    download_langs: bool = True,
    max_side: int = 2000,
    variant_limit: int = 0,
) -> dict[str, Any]:
    path = Path(image_path)
    cache_dir = Path(cache_dir)
    if not path.is_file():
        return {"ok": False, "error": f"image not found: {path}"}
    if not shutil.which("tesseract"):
        return {"ok": False, "error": "tesseract is not installed"}
    tessdir, usable = _tessdata_dir(cache_dir, langs, download=download_langs)
    try:
        with Image.open(path) as opened:
            if not rectify:
                try:
                    opened.draft("RGB", (max_side, max_side))
                except Exception:  # noqa: BLE001
                    pass
            image = ImageOps.exif_transpose(opened).convert("RGB")
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": f"cannot open image: {exc}"}
    if crop:
        values = [int(item) for item in crop]
        if len(values) == 4:
            left, top, width, height = values
            image = image.crop((left, top, left + max(1, width), top + max(1, height)))
    if rectify:
        image = rectify_image(image, rectify)
    variants = _ocr_variants(image, max_side=max(800, min(4000, int(max_side))))
    # The Khmer model is ~10x slower per pass; keep a single pass for it.
    auto_limit = 1 if "khm" in usable.split("+") else 3
    limit = max(1, min(len(variants), int(variant_limit) or auto_limit))
    variants = variants[:limit]
    results = []
    with _TESSERACT_LOCK:
        for name, variant in variants:
            temp = cache_dir / "ocr" / f"{hashlib.sha256(name.encode()).hexdigest()[:12]}.png"
            temp.parent.mkdir(parents=True, exist_ok=True)
            variant.save(temp)
            try:
                proc = subprocess.run(
                    [
                        "tesseract",
                        str(temp),
                        "stdout",
                        "-l",
                        usable,
                        "--psm",
                        str(max(0, min(13, int(psm)))),
                        "--tessdata-dir",
                        str(tessdir),
                        "-c",
                        "tessedit_create_tsv=1",
                    ],
                    capture_output=True,
                    timeout=60,
                    check=False,
                )
                text, confidence = _parse_tesseract_tsv(proc.stdout.decode("utf-8", errors="replace"))
                if text:
                    results.append(
                        {
                            "variant": name,
                            "text": text,
                            "confidence": round(confidence, 2),
                            "chars": len(text),
                        }
                    )
            except (OSError, subprocess.TimeoutExpired):
                continue
    results.sort(key=lambda item: (item["confidence"], item["chars"]), reverse=True)
    return {
        "ok": bool(results),
        "path": str(path),
        "languages_requested": langs,
        "languages_used": usable,
        "psm": psm,
        "best": results[0] if results else None,
        "variants": results[:5],
        "hint": "Crop and rectify the sign first; Khmer OCR needs at least ~30 px character height.",
    }


# ---------------------------------------------------------------------------
# Reverse image search
# ---------------------------------------------------------------------------


def _image_b64(path: Path, *, max_side: int = 1600, quality: int = 85) -> str:
    with Image.open(path) as opened:
        image = ImageOps.exif_transpose(opened).convert("RGB")
        image.thumbnail((max_side, max_side), Image.LANCZOS)
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", quality=quality)
        return base64.b64encode(buffer.getvalue()).decode()


def _google_vision_web(path: Path, api_key: str, *, cache_dir: Path) -> dict[str, Any]:
    url = "https://vision.googleapis.com/v1/images:annotate?" + urllib.parse.urlencode({"key": api_key})
    body = {
        "requests": [
            {
                "image": {"content": _image_b64(path)},
                "features": [
                    {"type": "WEB_DETECTION", "maxResults": 20},
                    {"type": "TEXT_DETECTION", "maxResults": 10},
                    {"type": "LANDMARK_DETECTION", "maxResults": 10},
                ],
            }
        ]
    }
    response = requests.post(url, json=body, timeout=60)
    response.raise_for_status()
    payload = response.json()
    result = (payload.get("responses") or [{}])[0]
    web = result.get("webDetection", {})
    return {
        "engine": "google_vision_web",
        "ok": bool(web or result.get("textAnnotations") or result.get("landmarkAnnotations")),
        "best_guess_labels": [item.get("label", "") for item in web.get("bestGuessLabels", [])],
        "web_entities": [
            {"description": item.get("description", ""), "score": item.get("score")}
            for item in web.get("webEntities", [])[:20]
        ],
        "pages": [
            {"url": item.get("url", ""), "title": item.get("pageTitle", "")}
            for item in web.get("pagesWithMatchingImages", [])[:20]
        ],
        "similar_images": [
            {"url": item.get("url", "")}
            for item in web.get("visuallySimilarImages", [])[:20]
        ],
        "text": "\n".join(item.get("description", "") for item in result.get("textAnnotations", [])[:5]),
        "landmarks": [
            {"description": item.get("description", ""), "score": item.get("score")}
            for item in result.get("landmarkAnnotations", [])[:10]
        ],
    }


def _bing_visual_search(path: Path, api_key: str) -> dict[str, Any]:
    url = "https://api.bing.microsoft.com/v7.0/images/visualsearch"
    with path.open("rb") as handle:
        files = {"image": (path.name, handle, "image/jpeg")}
        response = requests.post(
            url,
            headers={"Ocp-Apim-Subscription-Key": api_key, "User-Agent": USER_AGENT},
            files=files,
            timeout=60,
        )
    response.raise_for_status()
    payload = response.json()
    tags = payload.get("tags", [])
    pages = []
    entities = []
    for tag in tags:
        for action in tag.get("actions", []):
            if action.get("actionType") == "PagesIncluding":
                for item in action.get("data", {}).get("value", [])[:20]:
                    pages.append({"url": item.get("hostPageUrl", ""), "title": item.get("name", "")})
            if action.get("actionType") == "Entity":
                for item in action.get("data", {}).get("value", [])[:20]:
                    entities.append({"name": item.get("name", ""), "url": item.get("url", "")})
    return {"engine": "bing_visual_search", "ok": bool(pages or entities), "pages": pages, "entities": entities, "raw_tags": len(tags)}


def browser_reverse_image(
    image_path: str | Path,
    *,
    cache_dir: Path,
    mode: str = "lens",
    out_path: str | Path = "",
) -> dict[str, Any]:
    """Run the Playwright browser fallback for Lens/Yandex without API keys."""
    path = Path(image_path)
    cache_dir = Path(cache_dir)
    if not path.is_file():
        return {"ok": False, "error": f"image not found: {path}"}
    script = Path(__file__).resolve().parents[2] / "scripts" / "geo_browser.py"
    if not script.is_file():
        return {"ok": False, "error": f"browser helper not found: {script}"}
    output = Path(out_path) if out_path else cache_dir / f"browser_{mode}.png"
    output.parent.mkdir(parents=True, exist_ok=True)
    python_bin = shutil.which("python3") or "/usr/bin/python3"
    argv = [python_bin, str(script), "--mode", mode, "--image", str(path), "--out", str(output)]
    if shutil.which("xvfb-run"):
        argv = ["xvfb-run", "-a", *argv]
    else:
        argv.append("--headless")
    try:
        proc = subprocess.run(argv, capture_output=True, timeout=160, check=False)
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
    stdout = proc.stdout.decode("utf-8", errors="replace").strip()
    for line in reversed(stdout.splitlines()):
        try:
            payload = json.loads(line)
        except json.JSONDecodeError:
            continue
        payload["returncode"] = proc.returncode
        return payload
    return {
        "ok": False,
        "error": "browser helper returned no JSON",
        "stdout": stdout[-2000:],
        "stderr": proc.stderr.decode("utf-8", errors="replace")[-2000:],
    }


def reverse_image_search(
    image_path: str | Path,
    *,
    cache_dir: Path,
    public_url: str = "",
    engines: Iterable[str] | None = None,
) -> dict[str, Any]:
    """Reverse image search using configured keys; never silently uploads."""
    path = Path(image_path)
    cache_dir = Path(cache_dir)
    if not path.is_file():
        return {"ok": False, "error": f"image not found: {path}"}
    google_key = _env("GOOGLE_VISION_API_KEY", "CTF_HUNTER_GOOGLE_VISION_API_KEY")
    bing_key = _env("BING_SEARCH_KEY", "CTF_HUNTER_BING_SEARCH_KEY")
    requested = [item.strip().lower() for item in (engines or ["google_vision", "bing"]) if item.strip()]
    results: list[dict[str, Any]] = []
    errors: list[str] = []
    if "google_vision" in requested and google_key:
        try:
            results.append(_google_vision_web(path, google_key, cache_dir=cache_dir))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"google_vision: {type(exc).__name__}: {exc}")
    if "bing" in requested and bing_key:
        try:
            results.append(_bing_visual_search(path, bing_key))
        except Exception as exc:  # noqa: BLE001
            errors.append(f"bing: {type(exc).__name__}: {exc}")
    manual = []
    if public_url:
        encoded = requests.utils.quote(public_url, safe="")
        manual = [
            f"https://lens.google.com/uploadbyurl?url={encoded}",
            f"https://yandex.com/images/search?rpt=imageview&url={encoded}",
            f"https://www.bing.com/images/search?q=imgurl:{encoded}",
            f"https://tineye.com/search?url={encoded}",
        ]
    if not results and not google_key and not bing_key:
        try:
            browser = browser_reverse_image(path, cache_dir=cache_dir, mode="lens")
            if browser.get("text") or browser.get("ok"):
                results.append(
                    {
                        "engine": "google_lens_browser",
                        "ok": bool(browser.get("ok")),
                        "text": browser.get("text", "")[:15_000],
                        "links": browser.get("links", []),
                        "url": browser.get("url", ""),
                        "screenshot": browser.get("screenshot", ""),
                        "captcha": browser.get("captcha", False),
                        "has_visual_results": browser.get("has_visual_results", False),
                    }
                )
            else:
                errors.append(f"google_lens_browser: {browser.get('error', 'no results')}")
        except Exception as exc:  # noqa: BLE001
            errors.append(f"google_lens_browser: {type(exc).__name__}: {exc}")
    return {
        "ok": bool(results) or bool(manual),
        "engines_requested": requested,
        "configured": {
            "google_vision": bool(google_key),
            "bing": bool(bing_key),
            "google_lens_browser": True,
        },
        "results": results,
        "errors": errors,
        "manual_urls": manual,
        "hint": "Set GOOGLE_VISION_API_KEY or BING_SEARCH_KEY, or pass a public_url for Lens/Yandex/TinEye links.",
    }


# ---------------------------------------------------------------------------
# Street View / Mapillary
# ---------------------------------------------------------------------------


def streetview_lookup(
    lat: float,
    lon: float,
    *,
    cache_dir: Path,
    heading: int = 0,
    fov: int = 80,
    pitch: int = 0,
    size: str = "640x640",
    out_path: str | Path = "",
) -> dict[str, Any]:
    cache_dir = Path(cache_dir)
    key = _env("GOOGLE_MAPS_API_KEY", "CTF_HUNTER_GOOGLE_MAPS_API_KEY")
    if not key:
        return {
            "ok": False,
            "configured": False,
            "error": "GOOGLE_MAPS_API_KEY is not configured",
            "hint": "Enable Street View Static API and set GOOGLE_MAPS_API_KEY.",
        }
    meta_url = "https://maps.googleapis.com/maps/api/streetview/metadata?" + urllib.parse.urlencode(
        {"location": f"{lat:.7f},{lon:.7f}", "key": key}
    )
    meta = _http(cache_dir).get_json(meta_url, ttl=86_400)
    if meta.get("status") != "OK":
        return {"ok": False, "configured": True, "metadata": meta, "available": False}
    image_url = "https://maps.googleapis.com/maps/api/streetview?" + urllib.parse.urlencode(
        {
            "size": size,
            "location": f"{lat:.7f},{lon:.7f}",
            "heading": int(heading) % 360,
            "fov": max(10, min(120, int(fov))),
            "pitch": max(-90, min(90, int(pitch))),
            "key": key,
        }
    )
    data = _http(cache_dir).get_bytes(image_url, ttl=86_400)
    output = Path(out_path).expanduser() if out_path else cache_dir / "streetview" / f"sv_{lat:.6f}_{lon:.6f}.jpg"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(data)
    return {
        "ok": True,
        "configured": True,
        "available": True,
        "metadata": meta,
        "path": str(output),
        "size": len(data),
        "heading": int(heading) % 360,
        "fov": int(fov),
    }


def mapillary_lookup(
    lat: float,
    lon: float,
    *,
    cache_dir: Path,
    radius_m: int = 300,
    limit: int = 20,
) -> dict[str, Any]:
    cache_dir = Path(cache_dir)
    token = _env("MAPILLARY_TOKEN", "CTF_HUNTER_MAPILLARY_TOKEN")
    if not token:
        return {
            "ok": False,
            "configured": False,
            "error": "MAPILLARY_TOKEN is not configured",
            "hint": "Create a Mapillary API token and set MAPILLARY_TOKEN.",
        }
    bbox = _bbox_around(lat, lon, max(20, min(2_000, int(radius_m))))
    params = {
        "access_token": token,
        "fields": "id,captured_at,compass_angle,computed_geometry,thumb_1024_url,sequence",
        "bbox": f"{bbox['west']:.6f},{bbox['south']:.6f},{bbox['east']:.6f},{bbox['north']:.6f}",
        "limit": max(1, min(100, int(limit))),
    }
    url = "https://graph.mapillary.com/images?" + urllib.parse.urlencode(params)
    payload = _http(cache_dir).get_json(url, ttl=3_600)
    images = []
    for item in payload.get("data", []) if isinstance(payload, dict) else []:
        geometry = item.get("computed_geometry", {}) or {}
        coordinates = geometry.get("coordinates") or []
        images.append(
            {
                "id": item.get("id"),
                "captured_at": item.get("captured_at"),
                "compass_angle": item.get("compass_angle"),
                "lon": coordinates[0] if len(coordinates) > 0 else None,
                "lat": coordinates[1] if len(coordinates) > 1 else None,
                "thumb": item.get("thumb_1024_url", ""),
                "sequence": item.get("sequence", ""),
            }
        )
    return {"ok": bool(images), "configured": True, "count": len(images), "images": images}


# ---------------------------------------------------------------------------
# VLM
# ---------------------------------------------------------------------------


DEFAULT_VLM_PROMPT = (
    "You are a geolocation analyst. Describe every visible clue that can identify "
    "this place: country/region cues, language and script, road signs, billboards "
    "and brands, license plates, architecture, power lines, canals, terrain, and "
    "the sun/shadow direction. Read all visible text exactly. Finish with a short "
    "list of the most distinctive searchable features. Do not invent coordinates."
)


def vlm_describe(
    image_path: str | Path,
    *,
    prompt: str = DEFAULT_VLM_PROMPT,
    max_side: int = 1600,
) -> dict[str, Any]:
    path = Path(image_path)
    if not path.is_file():
        return {"ok": False, "configured": False, "error": f"image not found: {path}"}
    b64 = _image_b64(path, max_side=max_side)
    ollama = _env("OLLAMA_HOST")
    if ollama:
        model = _env("VLM_MODEL") or "llava"
        url = ollama.rstrip("/") + "/api/generate"
        response = requests.post(
            url,
            json={"model": model, "prompt": prompt, "images": [b64], "stream": False},
            timeout=120,
        )
        response.raise_for_status()
        payload = response.json()
        return {"ok": True, "configured": True, "provider": "ollama", "model": model, "text": payload.get("response", "")}
    api_key = _env("VLM_API_KEY", "OPENAI_API_KEY", "CTF_HUNTER_VLM_API_KEY")
    if not api_key:
        return {
            "ok": False,
            "configured": False,
            "error": "no VLM key is configured",
            "hint": "Set VLM_API_KEY/OPENAI_API_KEY (OpenAI-compatible) or OLLAMA_HOST.",
        }
    base = _env("VLM_BASE_URL") or "https://api.openai.com/v1"
    model = _env("VLM_MODEL") or "gpt-4o-mini"
    url = base.rstrip("/") + "/chat/completions"
    body = {
        "model": model,
        "max_tokens": 900,
        "messages": [
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": prompt},
                    {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}},
                ],
            }
        ],
    }
    response = requests.post(
        url,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json=body,
        timeout=120,
    )
    response.raise_for_status()
    payload = response.json()
    text = ""
    choices = payload.get("choices") or []
    if choices:
        message = choices[0].get("message", {})
        content = message.get("content", "")
        if isinstance(content, list):
            text = "\n".join(item.get("text", "") for item in content if isinstance(item, dict))
        else:
            text = str(content)
    return {"ok": bool(text), "configured": True, "provider": "openai-compatible", "model": model, "text": text}


# ---------------------------------------------------------------------------
# Scene report
# ---------------------------------------------------------------------------

_COORD_RE = re.compile(
    r"(?<![\d.])(?P<lat>-?(?:[0-8]?\d|90)\.\d{3,})\s*[, ]\s*(?P<lon>-?(?:1[0-7]\d|180|\d{1,2})\.\d{3,})(?![\d.])"
)
_PLUS_RE = re.compile(r"(?<![A-Z0-9])([2-9CFGHJMPQRVWX]{4,8}\+[2-9CFGHJMPQRVWX]{2,3})(?![A-Z0-9])")


def coordinate_hints(text: str) -> dict[str, Any]:
    coords = []
    for match in _COORD_RE.finditer(text or ""):
        lat, lon = float(match.group("lat")), float(match.group("lon"))
        if -90 <= lat <= 90 and -180 <= lon <= 180:
            coords.append({"lat": lat, "lon": lon, "source": "text", "value": match.group(0)})
    plus_codes = []
    for code in _PLUS_RE.findall((text or "").upper()):
        try:
            decoded = pluscode_decode(code)
            plus_codes.append({"code": code, **decoded})
        except Exception:  # noqa: BLE001
            continue
    return {"coordinates": coords[:20], "plus_codes": plus_codes[:20]}


def scene_report(
    image_path: str | Path,
    *,
    cache_dir: Path,
    prefix: str = "AICA",
    allow_network: bool = True,
    ocr_langs: str = "eng",
    include_vlm: bool = True,
    include_reverse: bool = True,
    lat: float | None = None,
    lon: float | None = None,
) -> dict[str, Any]:
    path = Path(image_path)
    cache_dir = Path(cache_dir)
    exif = exif_report(path, lat=lat, lon=lon)
    ocr = ocr_image(
        path,
        cache_dir=cache_dir,
        langs=ocr_langs,
        download_langs=allow_network,
        max_side=1600,
        variant_limit=2,
    )
    ocr_text = "\n".join(item.get("text", "") for item in (ocr.get("variants") or []))
    hints = coordinate_hints(ocr_text)
    vlm_result: dict[str, Any] = {"ok": False, "configured": False, "skipped": True}
    if include_vlm:
        try:
            vlm_result = vlm_describe(path)
        except Exception as exc:  # noqa: BLE001
            vlm_result = {"ok": False, "configured": False, "error": f"{type(exc).__name__}: {exc}"}
    reverse = {"ok": False, "configured": False, "skipped": True}
    if include_reverse and allow_network:
        try:
            reverse = reverse_image_search(path, cache_dir=cache_dir)
        except Exception as exc:  # noqa: BLE001
            reverse = {"ok": False, "error": f"{type(exc).__name__}: {exc}"}
    candidates: list[dict[str, Any]] = []
    gps = exif.get("gps")
    if gps:
        flagged = format_geo_flag(gps["lat"], gps["lon"], prefix=prefix)
        candidates.append(
            {
                "source": "exif_gps",
                "lat": flagged["lat"],
                "lon": flagged["lon"],
                "flag": flagged["value"],
                "confidence": 0.95,
            }
        )
    for item in hints["coordinates"]:
        flagged = format_geo_flag(item["lat"], item["lon"], prefix=prefix)
        candidates.append(
            {
                "source": "ocr_coordinate",
                "lat": flagged["lat"],
                "lon": flagged["lon"],
                "flag": flagged["value"],
                "confidence": 0.45,
                "raw": item["value"],
            }
        )
    for item in hints["plus_codes"]:
        flagged = format_geo_flag(item["lat"], item["lon"], prefix=prefix)
        candidates.append(
            {
                "source": f"plus_code:{item['code']}",
                "lat": flagged["lat"],
                "lon": flagged["lon"],
                "flag": flagged["value"],
                "confidence": 0.5,
            }
        )
    unique: dict[str, dict] = {}
    for item in candidates:
        unique.setdefault(item["flag"], item)
    next_actions = []
    if not gps:
        next_actions.append("No GPS in EXIF: use OCR on the sign, reverse image search, and the corridor scan.")
    if gps:
        next_actions.append("Confirm the coordinate on satellite/Street View and format the flag.")
        next_actions.append("If the target is not the camera position, run corridor_scan around the GPS point.")
    if hints["coordinates"] or hints["plus_codes"]:
        next_actions.append("Text contains coordinate-like values; verify them against map features before submitting.")
    next_actions.append("Use geo_corridor_scan on the likely city when the photo shows a pylon + canal + road.")
    return {
        "ok": True,
        "image": str(path),
        "exif": exif,
        "ocr": ocr,
        "vlm": vlm_result,
        "reverse_image": reverse,
        "coordinate_hints": hints,
        "flag_candidates": list(unique.values()),
        "next_actions": next_actions,
        "notes": [
            "A flag-shaped coordinate is a candidate, not a verified answer.",
            "Only an official platform acceptance marks a flag verified.",
        ],
    }
