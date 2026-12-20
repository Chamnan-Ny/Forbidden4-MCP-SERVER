---
id: geolocation-and-media-analysis-music-themed-landmark-geolocation-with-key-encoding-bsidessf-2026
name: Geolocation and Media Analysis - Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)
description: (strike-a-coord): 14 images of music-themed landmarks worldwide. For each location: 1. Identify the landmark via visual clues (signage, architecture, flags, distinctive features) 2. Each landmark has a musical connection (composer birthplace, concert hall, music museum) 3. A visual element at each location maps to a specific piano key number 4. The sequence of piano key numbers encodes the flag
category: osint
triggers: [music-themed landmark geolocation with key encoding bsidessf, image_osint, osint, geolocation, media, analysis, music-themed, landmark, key, encoding]
tools: [python]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-geolocation-and-media-analysis-music-themed-landmark-geoloc
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Geolocation and Media Analysis - Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-geolocation-and-media-analysis-music-themed-landmark-geolocation-with-key-encodin-9002af6.json` (`TECH-06559A82D1E6037B`)
**Source validation:** `imported`

## When to use

- Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)
- image_osint
- osint

## Steps

### 1. Recognize Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)

(strike-a-coord): 14 images of music-themed landmarks worldwide. For each location: 1. Identify the landmark via visual clues (signage, architecture, flags, distinctive features) 2. Each landmark has a musical connection (composer birthplace, concert hall, music museum) 3. A visual element at each location maps to a specific piano key number 4. The sequence of piano key numbers encodes the flag

### 2. Music-Themed Landmark Geolocation with Key Encoding (BSidesSF 2026)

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

## Placeholders to review

`MIDI`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
