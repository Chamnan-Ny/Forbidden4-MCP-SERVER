# hiCTF OSINT Writeup — chillin!!! (428 pts)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8DD308367BE2ABE0`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: OSINT/chillin!!!/chillin!!!.pdf
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/OSINT/chillin!!!/chillin!!!.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Category: Open-Source Intelligence (OSINT) • Author: Hidden Investigations • Final Flag: <REDACTED_FLAG>

## Concept

Category: Open-Source Intelligence (OSINT) • Author: Hidden Investigations • Final Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for hiCTF OSINT Writeup — chillin!!! (428 pts) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Executive Summary & Challenge Briefing
- (SHA-256:
- (JPEG JFIF 1.01,
- 2. Phase 1 — Static File Forensics & Metadata Inspection

## Tools

python, file, john

## Phases

### analysis: 1. Executive Summary & Challenge Briefing

chillin!!! is a 428-point OSINT geolocation challenge authored by Hidden Investigations (4 solves). Players receive a single ZIP archive ( ) containing an unlabelled photograph of a night-time crowd gathered inside a steep sandstone gorge and must determine the city, country, and exact 3m × 3m what3words grid address in the format . “This looks scary!! Am I tripping?? Where is this actually? yo!, get me the name and exact three words for this location.” Challenge Verified Value / Technical Speci

**Expected:** chillin.zip
...
<REDACTED_FLAG>
...
chillin!!!

### analysis: (SHA-256:

) Extracted Image

**Expected:** chillin.zip
...
739b2ecb2dfc823b786301de1022f0ea890f12af80ea1e38319206286c0157ec

### analysis: (JPEG JFIF 1.01,

px, 96 DPI, 140,054 bytes, zero EXIF metadata) Payload Target Landmark Al-Khazneh (The Treasury) Courtyard, Petra (Wadi Musa, Ma'an Governorate), Jordan Exact Target ( / Coordinates ) Final Flag Figure 1: Original challenge briefing card from the hiCTF platform showing the problem description, SHA-256 digest, and flag format specification. Page 1

**Expected:** file.jpg
907 × 590
...
30.322432° N, 35.451321° E
30° 19' 20.8" N, 35° 27' 04.8" E
...
///polite.solos.watchmaker
...
<REDACTED_FLAG>

### analysis: 2. Phase 1 — Static File Forensics & Metadata Inspection

Before conducting visual geolocation, standard digital forensics checks are executed on and the extracted artifact to rule out embedded GPS EXIF tags, file overlays, or steganographic payloads: Parsing the raw JPEG byte stream confirms a stripped JFIF container consisting strictly of

**Expected:** chillin.zip
...
file.jpg
...
$ sha256sum chillin.zip
739b2ecb2dfc823b786301de1022f0ea890f12af80ea1e38319206286c0157ec chillin.zip
$ unzip -la chillin.zip && file file.jpg
Length Date Time Name
140054 2026-10-29 11:56 file.jpg
file.jpg: JPEG image data, JFIF standard 1.01, density 96x96, baseline, precision 8, 907x5
90, components 3

### analysis: (SOI),

(16-byte JFIF 1.01 header), two quantization tables, (SOF0 baseline frame ), four Huffman tables, (Start of Scan at offset 609), and (EOI at offset 140,052 with zero trailing bytes). With no EXIF GPS tags or hidden archives present, the challenge relies entirely on visual geolocation and 360° panorama analysis.

**Expected:** FF D8
...
FF E0
FF DB
FF C0
907 × 590
...
FF C4
FF DA
FF D9

### analysis: 3. Phase 2 — De-Obfuscating the Mirrored Panorama Artifact

Direct reverse-image searches on initially fail or return generic canyon results because the challenge author introduced two deliberate visual transformations:  180° Opposite Camera Heading: Rather than capturing the famous carved facade of Al-Khazneh (The Treasury) , the screenshot looks in the opposite direction toward the dark northwest canyon wall and seated crowd, where pareidolia makes the shadowed rock formations resemble eerie faces (“This looks scary!! Am I tripping??”).  Horizontal

**Expected:** file.jpg
...
Image.Transpose.FLIP_LEFT_RIGHT

### analysis: 4. Phase 3 — Street View Photosphere & 3m × 3m Grid Pinpointing

Cross-referencing the restored image against Google Maps 360° Street View photospheres at The Treasury confirms every visual anchor in the scene: Night-Time 360° Panorama Match: The November 2018 night photosphere by Gmaps Fratticioli (Panorama ID ) captures the exact Petra by Night crowd, foreground camera tripod, and purple/blue spotlights illuminating the bushes beside the northwest wooden shop. Northwest Courtyard & Souvenir Shop Edge: The March 2023 daytime photosphere by John D'Orazio ( )

**Expected:** 1sCIHM0ogKEICAgICRprXXhgE
...
@30.3223972, 35.4513779

### analysis: (WGS84)

Target Courtyard Point (Flag Square) Adjacent NW Street View Camera The Treasury (Al- Khazneh) Map Pin Plaza Center Night Photosphere SW Courtyard Night Photosphere

**Expected:** 30.322432,
30° 19' 20.8" N,
///polite.solos.watchmaker
...
35.451321
35° 27' 04.8" E
...
30.3223972,
30° 19' 20.6" N,
///scythes.automobile.couple
...
35.4513779
35° 27' 05.0" E
...
30.3221392,
30° 19' 19.7" N,
///porters.chuckling.shelled
...
35.4517457
35° 27' 06.3" E
...
30.3220105,
30° 19' 19.2" N,
///backswing.evaluate.disappearing
...
35.4517323
35° 27' 06.2" E
...
30.3220030,
30° 19' 19.2" N,
///pouches.squishiest.relocating
...
35.4514942
35° 27' 05.4" E

### flag_recovery: 5. Reproducible Verification Script & Final Flag Assembly

The following standalone Python script automates archive verification, JPEG structure validation, horizontal image restoration, and final flag construction: Page 4

```python
import hashlib, zipfile
from PIL import Image
```

**Expected:** with open("chillin.zip", "rb") as f:
assert hashlib.sha256(f.read()).hexdigest() == "739b2ecb2dfc823b786301de1022f0ea890f12
af80ea1e38319206286c0157ec"
...
with zipfile.ZipFile("chillin.zip") as zf:
zf.extract("file.jpg")
...
im = Image.open("file.jpg")
im.transpose(Image.FLIP_LEFT_RIGHT).save("restored_petra_by_night.jpg")
...
city, country, w3w = "petra", "jordan", "polite.solos.watchmaker"
print(f"Flag: <REDACTED_FLAG>")
# Output: <REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `OSINT/chillin!!!/chillin!!!.pdf`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/OSINT/chillin!!!/chillin!!!.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
