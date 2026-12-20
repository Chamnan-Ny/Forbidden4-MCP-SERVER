# Photo geolocation toolkit

This server now has a local, map-backed geolocation pipeline for image OSINT.
It is deliberately explicit about what is configured: missing GPS, missing API
keys, captchas, and missing Street View coverage are reported, never guessed.

## What it does

- **EXIF / Geotag**: camera, timestamp + offset, GPS, digital zoom, field of
  view, and the capture-time sun azimuth / shadow heading.
- **OCR**: Tesseract with automatic Khmer language-pack bootstrap, perspective
  rectification, multiple preprocessing variants, and confidence ranking.
- **Open Location Code**: plus-code encode/decode, coordinate flag formatting
  and validation (`AICA{XX.XXXX,XXX.XXXX}`).
- **Map matching**: Overpass scans that rank transmission towers near trunk
  roads near waterways — the key signature for pylon/canal photos.
- **Satellite**: Esri/OSM/CARTO/OpenTopo tile mosaics with markers and caching.
- **Street level**: Google Street View (key) and Mapillary (token), plus a
  best-effort Playwright browser fallback.
- **Reverse image**: Google Vision WEB_DETECTION / Bing Visual Search when keys
  are set. Without keys it uses a Playwright Google Lens upload fallback
  (`context.request` upload + results page), plus manual Yandex/TinEye links.
- **VLM**: optional OpenAI-compatible or Ollama scene description and sign
  reading.

## Tools

| Tool | Purpose |
|---|---|
| `geo_scene_report` | Full triage: EXIF, OCR, optional VLM/reverse search, flag candidates |
| `geo_exif` | EXIF + optional sun/shadow heading |
| `geo_ocr` | Rectified Tesseract OCR (`langs="eng+khm"`, `rectify=[x1..y4]`) |
| `geo_reverse_image` | Google Vision/Bing web detection, or manual pivot links |
| `geo_corridor_scan` | Rank towers near roads near waterways |
| `geo_tile_mosaic` | Stitch a satellite/topo mosaic with markers |
| `geo_geocode` / `geo_reverse_geocode` | Nominatim search / address lookup |
| `geo_pluscode` | Encode or decode an Open Location Code |
| `geo_format_flag` / `geo_parse_flag` | Format and range-check coordinate flags |
| `geo_streetview` | Coverage check + Street View image (key) |
| `geo_mapillary` | Nearby Mapillary images (token) |
| `geo_vlm` | VLM scene description (OpenAI-compatible or Ollama) |
| `geo_osm_features` | Nearby OSM POIs/roads/waterways by tag |
| `geo_browser_pivot` | Playwright fallback for Lens/Yandex upload or Street View |

## Provider configuration

Add these to `.env` or the environment. All are optional; the tools report
`configured: false` when unset.

```bash
# Google Street View Static API
CTF_HUNTER_GOOGLE_MAPS_API_KEY=

# Google Cloud Vision (WEB_DETECTION; best reverse-image option)
CTF_HUNTER_GOOGLE_VISION_API_KEY=

# Bing Visual Search
CTF_HUNTER_BING_SEARCH_KEY=

# Mapillary street-level imagery
CTF_HUNTER_MAPILLARY_TOKEN=

# OpenAI-compatible VLM, or a local Ollama host
CTF_HUNTER_VLM_API_KEY=
CTF_HUNTER_VLM_BASE_URL=
CTF_HUNTER_VLM_MODEL=
CTF_HUNTER_OLLAMA_HOST=
```

The tools also accept the unprefixed names (`GOOGLE_VISION_API_KEY`, etc.).
`browser_pivot` uses the system Playwright and Chromium; it does not need the
server venv to have Playwright installed.

## Recommended workflow

1. `geo_scene_report(challenge_id=..., allow_network=true)`.
   If EXIF has GPS, the report already includes a formatted candidate.
2. If there is no GPS, crop the sign and run
   `geo_ocr(..., crop=[left,top,width,height], rectify=[x1,y1,x2,y2,x3,y3,x4,y4], langs="khm")`.
   Full-image OCR defaults to English for speed; Khmer is much slower.
3. Run `geo_reverse_image` (with a key) or `geo_browser_pivot(mode="lens")`.
   Treat a visual match as a lead, not a coordinate.
4. From the sign's city/province, run `geo_corridor_scan(lat, lon, radius_m=3000..8000)`.
   For a large double-circuit lattice tower, add `voltage_filter="230000"`; try
   `"115000"` for a smaller tower. Inspect the top candidates (road distance,
   water distance, voltage).
5. Confirm the exact spot with `geo_tile_mosaic` (Esri) or
   `geo_streetview` / `geo_browser_pivot(mode="streetview")`.
6. Format with `geo_format_flag(lat, lon, prefix="AICA")` and check the
   decimals with `geo_parse_flag`.

The autonomous engine also runs `osint.image_geolocation`: EXIF, sun heading,
OCR, and a corridor scan when GPS is present. The reusable technique is
`knowledge/playbooks/photo-geolocation-powerline-canal.json`, and the
executable skill is `skills/osint/geolocation.md`.

## Example: pylon + canal photo

```text
geo_exif(image_path="photo.jpg", lat=11.55, lon=104.83)
  -> no GPS, timestamp 2026-12-02T16:51:42+07:00,
     sun azimuth 245.4°, shadow heading 65.4°

geo_ocr(image_path="sign-crop.png", langs="khm", rectify=[...])
  -> route shield / province words (noisy; verify on the map)

geo_corridor_scan(lat=11.55, lon=104.83, radius_m=4000)
  -> tower 11.567342,104.806184, road 19.1 m, 230 kV line 0 m

geo_tile_mosaic(south=11.56, north=11.575, west=104.795, east=104.815,
                zoom=16, markers=[{"lat":11.XXXX,"lon":104.XXXX,"label":"target"}])
  -> compare canal side, road width, pylon, and warehouse layout

geo_format_flag(11.XXXX, 104.XXXX)
  -> AICA{11.XXXX,104.XXXX}
```

## Limitations

- **Reverse image search without keys uses the browser fallback.** It uploads
  through the browser context and reads the Lens results page; this works in
  testing, but Google can still show a captcha. Prefer `GOOGLE_VISION_API_KEY`
  or `BING_SEARCH_KEY` for production volume.
- **Street View coverage is sparse.** `geo_streetview` returns
  `available: false` when Google has no panorama. Mapillary is an alternative.
- **Khmer OCR is hard.** Crop and rectify the sign; at least ~30 px character
  height is needed. Treat OCR as a hint and verify words on the map.
- **Imagery age.** Esri/Google mosaics may predate the photo; compare road
  layout and buildings, not just colors.
- **No automatic captcha solving or proxies.** The browser fallback uses a
  persistent profile but does not bypass provider protections.
- **Do not upload a private image to a third-party host without permission.**
  The key-based APIs send the image only to the configured provider.
- A flag-shaped coordinate is a candidate; only an official platform
  acceptance or a captured service acceptance marks it verified.

## Tests

```bash
.venv/bin/pytest -q tests/test_geolocation.py
.venv/bin/python scripts/sync_skills.py --force
```
