# Geolocation and Media Analysis - Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06559A82D1E6037B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/geolocation-and-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#music-themed-landmark-geolocation-with-key-encoding-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(strike-a-coord): 14 images of music-themed landmarks worldwide. For each location: 1. Identify the landmark via visual clues (signage, architecture, flags, distinctive features) 2. Each landmark has a musical connection (composer birthplace, concert hall, music museum) 3. A visual element at each location maps to a specific piano key number 4. The sequence of piano key numbers encodes the flag

## Concept

Apply the documented Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (strike-a-coord): 14 images of music-themed landmarks worldwide. For each location: 1. Identify the landmark via visual clues (signage, architecture, flags, distinctive features) 2
- Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)

## Tools

python

## Phases

### analysis: Recognize Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)

(strike-a-coord): 14 images of music-themed landmarks worldwide. For each location: 1. Identify the landmark via visual clues (signage, architecture, flags, distinctive features) 2. Each landmark has a musical connection (composer birthplace, concert hall, music museum) 3. A visual element at each location maps to a specific piano key number 4. The sequence of piano key numbers encodes the flag

### exploitation: Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)

Apply the documented music-themed landmark geolocation with key encoding (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
# Piano key encoding: each landmark yields a key number (1-88)
# Key numbers map to characters
piano_keys = [35, 67, 42, ...]  # Recovered from each landmark

# Common encodings: direct ASCII, MIDI note numbers, or custom mapping
flag = ""
for key in piano_keys:
    # If keys map to ASCII: key + offset
    flag += chr(key + 32)  # Example offset
print(flag)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/geolocation-and-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#music-themed-landmark-geolocation-with-key-encoding-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
