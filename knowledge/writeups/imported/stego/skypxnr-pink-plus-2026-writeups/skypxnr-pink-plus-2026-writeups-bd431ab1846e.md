# PINK{} Challenge Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5DB353470D879D86`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: steganography/sus.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/steganography/sus.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** Unknown
**Difficulty:** 

## Description

A .lim2 file has a header containing the length of a JSON manifest (map.json), followed by binary asset blobs. Each blob is indexed by a 36-byte UUID and a 4-byte length integer, then the raw payload. Most payloads are DXT1/DXT5 .dds textures, with some .png images and .wav audio.

## Concept

A .lim2 file has a header containing the length of a JSON manifest (map.json), followed by binary asset blobs. Each blob is indexed by a 36-byte UUID and a 4-byte length integer, then the raw payload. Most payloads are DXT1/DXT5 .dds textures, with some .png images and .wav audio.

## Objective

Reproduce the documented solution for PINK{} Challenge Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 4: `gus
- Part 8: `_is
- Part 9: `_the
- Reconstructed Flag

## Tools

python, file

## Phases

### analysis: Part 4: `gus`

Location: map.json, inside the util-button1 object (Skeld/Polus emergency meeting button) Method: Inspect customText.EmergencyDuringCrisis:

Documented artifact:
"EmergencyDuringCrisis": "EMERGENCY MEETINGS CANNOT BE CALLED DURING CRISIS\n4: gus"

### analysis: Part 8: `_is`

Location: map.json layer and room names: ODogX2lz= Method: Base64 decode:

```python
base64_decode("ODogX2lz=")  # -> "8: _is"
```

### analysis: Part 9: `_the`

Location: Two sprites that join seamlessly: Right side: 8d8af1d1-ff15-49aa-8723-0ac83062b894 (water tile in the ODogX2lz= room) Left side: 370b6722-06a5-4b40-acdd-0628959d1eeb (Polus vent sprite) Method: Place them side by side to form the Base64 string OTogX3RoZQ==:

```python
base64_decode("OTogX3RoZQ==")  # -> "9: _the"
```

### flag_recovery: Reconstructed Flag

Combined in order:

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `steganography/sus.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/steganography/sus.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
