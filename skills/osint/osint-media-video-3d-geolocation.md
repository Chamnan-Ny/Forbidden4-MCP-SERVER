---
id: osint-media-video-3d-geolocation
name: Video and 3D geolocation evidence
description: "Geolocate images/video by combining EXIF, OCR signs, sun/shadow direction, skyline/terrain, street-level imagery, satellite tiles, and multi-frame timing."
category: osint
triggers: ["geolocation", "photo location", "where is this", "video location", "sun angle", "shadow", "skyline", "street view", "mapillary", "satellite", "sign ocr"]
tools: ["python3"]
optional_tools: ["exiftool", "tesseract", "ffmpeg", "python3", "curl"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, osint-geolocation-photo]
references: [skill:osint-category-overview, skill:osint-geolocation-photo]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/OSINT-Forge-Community/osint-forge-skills"
source_license: "Apache-2.0"
---
# Video and 3D geolocation evidence

Use for image/video geolocation challenges. Combine independent clues and
verify candidate locations rather than trusting one metadata field.

## Workflow

1. **Metadata/extraction**: EXIF/XMP/comment, GPS, capture time/device,
   video frames/subtitles/audio; OCR readable signs in multiple languages;
   note mirrored/edited frames.
2. **Solar/geometry**: estimate capture date/time and shadow direction/length
   (use sun-position calculation), building orientation, camera bearing, and
   terrain; use video motion/parallax for relative layout.
3. **Scene clues**: shop/brand names, license plates, language/script, road
   markings, utility poles/gauge, vegetation, architecture, license/registry
   numbers, calendar/clock clues.
4. **Hypothesis generation**: produce several candidate coordinates/regions;
   query map/Street View/Mapillary/satellite tiles within authorized tools;
   compare landmarks, building shapes, road curvature, and visible signage.
5. **Verification**: require at least two independent matching clues (e.g.,
   sign text + building geometry + shadow angle). Record coordinates, bearing,
   and uncertainty; reject near matches unless geometry confirms.

## Guardrails

Use public imagery only within authorized scope; do not expose private
individuals' addresses. If GPS/EXIF is absent, state that clearly and base the
candidate on scene evidence.

## Research basis

- Source lead: https://github.com/OSINT-Forge-Community/osint-forge-skills (Apache-2.0)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["exif", "gps", "camera", "comment", "description", "jpeg", "png", "mp4", "sign", "calendar"]
optional = ["exiftool", "tesseract", "ffmpeg", "python3", "curl"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
