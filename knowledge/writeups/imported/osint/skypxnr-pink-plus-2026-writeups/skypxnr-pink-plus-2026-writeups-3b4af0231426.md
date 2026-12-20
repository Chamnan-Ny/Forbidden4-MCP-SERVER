# OSINT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-583350DA0D7D162E`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: OSINT/💧.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/OSINT/💧.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** Unknown
**Difficulty:** 

## Description

A web-based GeoGuessr-style challenge presenting a 360° interactive panorama (pano.jpg) overlooking a shoreline. The goal is to submit the exact GPS coordinates where the panorama was shot.

## Concept

A web-based GeoGuessr-style challenge presenting a 360° interactive panorama (pano.jpg) overlooking a shoreline. The goal is to submit the exact GPS coordinates where the panorama was shot.

## Objective

Reproduce the documented solution for OSINT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Investigation & Geolocation

## Phases

### analysis: Investigation & Geolocation

1. Visual Landmark Identification: Looking west across the water in pano.jpg, two distinctive 55-meter tall church towers with baroque onion domes are visible on the horizon. Cross-referencing architectural styles around German and Swiss alpine lakes identified these as the Schlosskirche Friedrichshafen (Castle Church) located on Lake Constance (*Bodensee*), Baden-Württemberg, Germany. 2. Foreground & Perspective Matching: The camera was placed directly on a pebble beach with a curved concrete p

```javascript
// Exact camera placement on the beach
selectedLat = 47.6509165;
selectedLon = 9.4757084;
submitButton.disabled = false;
submitButton.click();
```

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `OSINT/💧.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/OSINT/💧.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
