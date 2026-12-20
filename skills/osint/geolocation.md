---
id: osint-geolocation-photo
name: Photo geolocation — EXIF, signs, pylons, canals
description: Geolocate a photo from EXIF, OCR sign text, sun heading, transmission-line towers, roads, and waterways.
category: osint
triggers: [geolocation, where is this, identify the location, coordinates, exif, gps, photo location, pylon, canal]
tools: [exiftool, tesseract, python3, curl]
artifacts: [.jpg, .jpeg, .png, .tif, .tiff, .webp]
requires: [attachment]
auto: true
trusted: true
priority: 94
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [osint-category-overview, challenge-cache-me-outside-8dd8c9]
references: [skill:osint-category-overview, skill:challenge-cache-me-outside-8dd8c9]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Photo geolocation

Work in this order. Stop as soon as an exact coordinate is supported by map
evidence; a billboard or a store name is a lead, not the coordinate.

## 1. Metadata, orientation, and sun heading

```bash
exiftool -a -G1 -s "{attachment}" 2>/dev/null | grep -aiE 'gps|date|offset|make|model|lens|focal|zoom|orientation|field of view|unique' | head -60
```

```python
from PIL import Image, ImageOps
from pathlib import Path
from datetime import datetime, timezone, timedelta
import math, re

path = Path(r"{attachment}")
with Image.open(path) as im:
    im = ImageOps.exif_transpose(im)
    print("size", im.size, "format", im.format)
    exif = im.getexif()
    for key, value in exif.items():
        print(key, value)
```

If GPS exists, convert it and compute the sun azimuth/elevation at the EXIF
timestamp. Shadows point opposite the sun azimuth; use that to decide the road
bearing (for example, a 65° shadow heading means the camera looks roughly NNW).

## 2. OCR the sign

Crop the sign first; full-frame OCR is usually wasted. Rectify a perspective
crop with an 8-value quadrilateral (TL, TR, BR, BL), then OCR:

```bash
mkdir -p /tmp/geo-tessdata
cp /usr/share/tesseract-ocr/*/tessdata/eng.traineddata /tmp/geo-tessdata/ 2>/dev/null || true
[ -f /tmp/geo-tessdata/khm.traineddata ] || curl -sL --max-time 60 -o /tmp/geo-tessdata/khm.traineddata \
  https://github.com/tesseract-ocr/tessdata_best/raw/main/khm.traineddata
tesseract "{attachment}" stdout -l eng+khm --psm 6 \
  --tessdata-dir /tmp/geo-tessdata -c tessedit_create_tsv=1 2>/dev/null | head -40
```

For a sign in the image, use Python + Pillow to crop and rectify (or call `geo_ocr` with `crop=[left,top,width,height]`):

```python
from PIL import Image
from pathlib import Path
im = Image.open(r"{attachment}").convert("RGB")
# points: x1,y1 (TL), x2,y2 (TR), x3,y3 (BR), x4,y4 (BL) in source pixels
pts = [0, 0, 100, 0, 100, 50, 0, 50]
x1,y1,x2,y2,x3,y3,x4,y4 = pts
w = max(int(((x2-x1)**2+(y2-y1)**2)**0.5), int(((x3-x4)**2+(y3-y4)**2)**0.5))
h = max(int(((x4-x1)**2+(y4-y1)**2)**0.5), int(((x3-x2)**2+(y3-y2)**2)**0.5))
out = im.transform((w, h), Image.QUAD, (x1,y1,x4,y4,x3,y3,x2,y2), Image.BICUBIC)
out.save("/tmp/geo-sign.png")
print("saved /tmp/geo-sign.png", out.size)
```

Read every legible word: city/province names, route numbers, airport symbols,
distances, and brand names. Khmer OCR is noisy; treat it as a hint and verify
against the map.

## 3. Reverse image search

If the image can be hosted at a public URL, open the pivots directly:

```bash
echo "https://lens.google.com/uploadbyurl?url=<PUBLIC_URL>"
echo "https://yandex.com/images/search?rpt=imageview&url=<PUBLIC_URL>"
echo "https://www.bing.com/images/search?q=imgurl:<PUBLIC_URL>"
echo "https://tineye.com/search?url=<PUBLIC_URL>"
```

With `GOOGLE_VISION_API_KEY`, use WEB_DETECTION; with `BING_SEARCH_KEY`, use
Bing Visual Search. With no key, the server's `geo_reverse_image` uses a
Playwright Google Lens upload fallback (browser-context upload + results page)
and returns the Lens AI Overview and matches. If the browser shows a captcha,
report it; do not invent a match.

## 4. Match the scene to OSM features

A pylon + road + canal is a searchable map signature. Around a candidate city
center, query Overpass for towers, roads, waterways, and boundaries, then rank
towers by distance to the road and the water:

```python
import json, math, urllib.parse, urllib.request
lat, lon, radius = 11.55, 104.83, 4000
q = f'''[out:json][timeout:60];
(
  node["power"="tower"](around:{radius},{lat},{lon});
  way["power"="line"](around:{radius},{lat},{lon});
  way["highway"~"^(trunk|primary|secondary)$"](around:{radius},{lat},{lon});
  way["waterway"~"^(canal|river|stream|ditch|drain)$"](around:{radius},{lat},{lon});
);
out geom tags;'''
req = urllib.request.Request("https://overpass-api.de/api/interpreter",
    data=urllib.parse.urlencode({"data": q}).encode(),
    headers={"User-Agent": "ctf-geo/1.0"})
data = json.load(urllib.request.urlopen(req, timeout=90))
print("elements", len(data.get("elements", [])))
print(json.dumps(data.get("elements", [])[:5], indent=1)[:4000])
```

Rank towers where road distance < 200 m and water distance < 300 m. If the
tower is clearly a large double-circuit line, filter to `voltage=230000` first;
then try `115000`. Inspect the top three on satellite, not all of them.

## 5. Satellite confirmation

Fetch a small Esri World Imagery mosaic around a candidate and save it for
visual comparison:

```python
import io, math, urllib.request
from PIL import Image
lat, lon, z = 11.XXXX, 104.XXXX, 17
def deg2num(lat, lon, z):
    n = 2 ** z
    return ((lon + 180) / 360 * n,
            (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n)
x, y = deg2num(lat, lon, z)
tx, ty = int(x), int(y)
img = Image.new("RGB", (768, 768))
for dx in range(-1, 2):
    for dy in range(-1, 2):
        u = f"https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{ty+dy}/{tx+dx}"
        try:
            im = Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "ctf-geo/1.0"}), timeout=30).read())).convert("RGB")
            img.paste(im, ((dx + 1) * 256, (dy + 1) * 256))
        except Exception as e:
            print("tile", dx, dy, e)
img.save("/tmp/geo-mosaic.png")
print("saved /tmp/geo-mosaic.png")
```

Compare the canal side, road width, pylon position, billboard, and building
layout. Do not accept a coordinate that only matches the city or the store.

## 6. Format the answer

```python
lat, lon = 11.XXXX, 104.XXXX
print(f"PREFIX{{{lat:.4f},{lon:.4f}}}")
```

Record the exact source (image + offset/feature) in the evidence. Round only at
the final formatting step; keep the unrounded coordinate in notes.
