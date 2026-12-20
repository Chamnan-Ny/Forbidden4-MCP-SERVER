---
id: osint-reverse-image-visual
name: Reverse image and visual OSINT
description: Extract image metadata/hashes and run reverse-image pivots with Lens, Yandex, Bing, TinEye, or Google Vision.
category: osint
triggers: [reverse image, image search, visual osint, exif, photo]
tools: [exiftool, sha256sum, curl, python3]
artifacts: [.jpg, .jpeg, .png, .webp, .gif]
requires: [attachment]
auto: true
trusted: true
priority: 88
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
# Reverse image and visual OSINT

## 1. Metadata and hash

```bash
exiftool -a -G1 -s "{attachment}" 2>/dev/null | head -80
sha256sum "{attachment}" 2>/dev/null
strings -a "{attachment}" | grep -aE 'flag|http|GPS|software|unique' | head -40
```

## 2. Host the image for URL-based pivots

Most engines accept an image URL. If you have a public URL, use it directly.
Do not upload a private challenge image to a third-party host without the
user's permission. When a public URL is available:

```bash
PUBLIC="https://example.invalid/image.jpg"
echo "Google Lens: https://lens.google.com/uploadbyurl?url=$PUBLIC"
echo "Yandex:      https://yandex.com/images/search?rpt=imageview&url=$PUBLIC"
echo "Bing:        https://www.bing.com/images/search?q=imgurl:$PUBLIC"
echo "TinEye:      https://tineye.com/search?url=$PUBLIC"
```

## 3. Key-based APIs (no public host needed)

Google Cloud Vision Web Detection accepts the image bytes and returns matching
pages, entities, similar images, OCR, and landmarks:

```bash
KEY="${GOOGLE_VISION_API_KEY:?set GOOGLE_VISION_API_KEY}"
python3 - <<'PY'
import base64, json, os, urllib.request
key = os.environ["GOOGLE_VISION_API_KEY"]
with open(r"{attachment}", "rb") as f:
    content = base64.b64encode(f.read()).decode()
body = {"requests": [{"image": {"content": content}, "features": [
    {"type": "WEB_DETECTION", "maxResults": 20},
    {"type": "TEXT_DETECTION", "maxResults": 10},
    {"type": "LANDMARK_DETECTION", "maxResults": 10}]}]}
req = urllib.request.Request(
    "https://vision.googleapis.com/v1/images:annotate?key=" + key,
    data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
result = json.load(urllib.request.urlopen(req, timeout=60))
print(json.dumps(result, indent=1)[:12000])
PY
```

Bing Visual Search accepts the binary directly:

```bash
KEY="${BING_SEARCH_KEY:?set BING_SEARCH_KEY}"
curl -sS --max-time 60 -X POST \
  -H "Ocp-Apim-Subscription-Key: $KEY" \
  -F "image=@{attachment}" \
  "https://api.bing.microsoft.com/v7.0/images/visualsearch" | head -c 12000
```

If neither key is present, use the built-in browser fallback:
`geo_reverse_image` uploads through the Playwright context and reads the Google
Lens results page without a key. If it hits a captcha, say so and use the URL
pivots above. Do not invent matches.

## 4. Use the results

- `pagesWithMatchingImages` / Bing `PagesIncluding` often expose the exact
  landmark, event, or store.
- `bestGuessLabels` and `webEntities` are hints; verify the candidate on a map.
- `landmarkAnnotations` can name a building but not the camera coordinate.
- OCR from the image (Khmer, Thai, etc.) is often the decisive clue. Pair this
  with the geolocation skill's corridor scan and satellite check.

## Expected

A matching public page, a landmark, readable sign text, or a map candidate
that can be confirmed with satellite/Street View. A visual match alone is not
an exact coordinate.
