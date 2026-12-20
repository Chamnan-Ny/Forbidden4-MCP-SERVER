# Geolocation and Media Analysis - Google Street View Panorama Matching (EHAX 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2622202810101669`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/geolocation-and-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#google-street-view-panorama-matching-ehax-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(amnothappyanymore): Challenge image is a cropped section of a Google Street View panorama. Must identify the exact panorama ID and coordinates.

## Concept

Apply the documented Google Street View Panorama Matching (EHAX 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Google Street View Panorama Matching (EHAX 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (amnothappyanymore): Challenge image is a cropped section of a Google Street View panorama. Must identify the exact panorama ID and coordinates.
- Google Street View Panorama Matching (EHAX 2026)

## Tools

python, numpy

## Phases

### analysis: Recognize Google Street View Panorama Matching (EHAX 2026)

(amnothappyanymore): Challenge image is a cropped section of a Google Street View panorama. Must identify the exact panorama ID and coordinates.

### exploitation: Google Street View Panorama Matching (EHAX 2026)

Apply the documented google street view panorama matching (ehax 2026) technique with challenge-specific parameters and inspect the result.

```python
# Street View metadata API (check if coverage exists)
# GET https://maps.googleapis.com/maps/api/streetview/metadata?location=LAT,LNG&key=KEY

# Street View image API
# GET https://maps.googleapis.com/maps/api/streetview?size=640x480&location=LAT,LNG&heading=90&key=KEY

# Panorama ID from page source (parsed from JavaScript):
# Look for panoId in page data structures
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/geolocation-and-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#google-street-view-panorama-matching-ehax-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
