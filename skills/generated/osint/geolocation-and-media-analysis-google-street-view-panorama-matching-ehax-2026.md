---
id: geolocation-and-media-analysis-google-street-view-panorama-matching-ehax-2026
name: Geolocation and Media Analysis - Google Street View Panorama Matching (EHAX 2026)
description: (amnothappyanymore): Challenge image is a cropped section of a Google Street View panorama. Must identify the exact panorama ID and coordinates.
category: osint
triggers: [google street view panorama matching ehax 2026, image_osint, osint, geolocation, media, analysis, google, street, view, panorama]
tools: [python, numpy]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: tested
source_playbook: ljagiello-ctf-skills-geolocation-and-media-analysis-google-street-view-panorama
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Geolocation and Media Analysis - Google Street View Panorama Matching (EHAX 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-geolocation-and-media-analysis-google-street-view-panorama.json` (`TECH-2622202810101669`)
**Source validation:** `tested`

## When to use

- Google Street View Panorama Matching (EHAX 2026)
- image_osint
- osint

## Steps

### 1. Recognize Google Street View Panorama Matching (EHAX 2026)

(amnothappyanymore): Challenge image is a cropped section of a Google Street View panorama. Must identify the exact panorama ID and coordinates.

### 2. Google Street View Panorama Matching (EHAX 2026)

Apply the documented google street view panorama matching (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
# Street View metadata API (check if coverage exists)
# GET https://maps.googleapis.com/maps/api/streetview/metadata?location=LAT,LNG&key=KEY

# Street View image API
# GET https://maps.googleapis.com/maps/api/streetview?size=640x480&location=LAT,LNG&heading=90&key=KEY

# Panorama ID from page source (parsed from JavaScript):
# Look for panoId in page data structures
```

## Placeholders to review

`GET`, `LAT`, `LNG`, `KEY`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
