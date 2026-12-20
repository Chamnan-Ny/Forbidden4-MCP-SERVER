# Geolocation and Media Analysis - What3Words (W3W) Geolocation (UTCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C0A82BE8973B9CAD`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/geolocation-and-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#what3words-w3w-geolocation-utctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(W3W1/W3W2/W3W3): Photo of a location. Find the exact What3Words address (3-meter precision grid). Flag format: .

## Concept

Apply the documented What3Words (W3W) Geolocation (UTCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented What3Words (W3W) Geolocation (UTCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (W3W1/W3W2/W3W3): Photo of a location. Find the exact What3Words address (3-meter precision grid). Flag format: .
- What3Words (W3W) Geolocation (UTCTF 2026)

## Phases

### analysis: Recognize What3Words (W3W) Geolocation (UTCTF 2026)

(W3W1/W3W2/W3W3): Photo of a location. Find the exact What3Words address (3-meter precision grid). Flag format: .

### exploitation: What3Words (W3W) Geolocation (UTCTF 2026)

Apply the documented what3words (w3w) geolocation (utctf 2026) technique with challenge-specific parameters and inspect the result.

**Expected:** # Navigate to what3words.com and enter coordinates:
# Format: latitude, longitude (e.g., 30.2870, -97.7415)
# Or click on the map at the exact location

# The W3W API requires an API key (not always available in CTF):
# GET https://api.what3words.com/v3/convert-to-3wa?coordinates=30.2870,-97.7415&key=API_KEY

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/geolocation-and-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#what3words-w3w-geolocation-utctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
