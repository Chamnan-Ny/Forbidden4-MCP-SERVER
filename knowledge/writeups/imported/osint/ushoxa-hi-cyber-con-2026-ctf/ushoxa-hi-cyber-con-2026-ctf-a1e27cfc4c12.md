# CTF Writeup: The Reason for the Photograph

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AD1C7D4691B3422`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: OSINT/The Reason for the Photograph/The Reason for the Photograph.pdf
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/OSINT/The%20Reason%20for%20the%20Photograph/The%20Reason%20for%20the%20Photograph.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Attribute Details Challenge The Reason for the Photograph (OSINT / GEOINT) Title Provided

## Concept

The second paragraph of the prompt encodes the exact archaeological and etymological backstory of the site: “Primordial megaliths”: Points to a pre-Hispanic Mesoamerican site built using monumental megalithic granite masonry rather than typical limestone or stucco ( Mesoweb — Akira Kaneko, 2011 ). “They christened this sanctuary for a faith it never served, mistaking primordial megaliths for a house of prayer. Time preserved the lie in its name, but the mountain remembers.”: Identifies Zona Arqueológica de Iglesia Vieja (“Old Church”), located 4 km north of Tonalá, Chiapas, Mexico, atop Cerro de la Cruz in the Sierra Madre de Chiapas ( Wikipedia — Zona arqueológica de Iglesia Vieja ). Built

## Objective

Reproduce the documented solution for CTF Writeup: The Reason for the Photograph and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- (SHA-256:
- Capture
- INAH
- Clearing”

## Tools

file

## Phases

### analysis: (SHA-256:

Archive ) Extracted ( lossless RGB PNG screenshot, stripped of EXIF and GPS metadata) Image Flag Format Solved Flag “Why frame a clearing when the ruins are right here?” “Because anyone can take a picture of what they are looking at. I wanted a picture from where I stood.” “So the true attraction is at your back?” “Exactly. What mattered wasn't in front of the lens.” They christened this sanctuary for a faith it never served, mistaking primordial megaliths for a house of prayer. Time preserved t

**Expected:** the-reason-for-the-photograph.zip
...
186ac4022dd75e5538446758d0b8b2d26bac21362002a9b1b0c1aa2bce995d79
...
place.jpg
1456 × 720
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>
...
1456 × 720
place.jpg

### analysis: Capture

Unpacking produces a single image named . Inspecting the binary header reveals that the file is actually a lossless PNG screen capture (~2:1 aspect ratio) with no EXIF tags, camera serial numbers, or embedded GPS coordinates: 1 Performing visual forensics on the image isolates four distinct geometric and archaeological markers that narrow down both the capture mechanism and the physical setting:  Rectilinear 360° Projection Distortion: Severe radial stretching in the upper-left and upper-right

**Expected:** the-reason-for-the-photograph.zip
place.jpg
...
1456 × 720
...
sha256sum the-reason-for-the-photograph.zip
# 186ac4022dd75e5538446758d0b8b2d26bac21362002a9b1b0c1aa2bce995d79
unzip the-reason-for-the-photograph.zip && file place.jpg
# place.jpg: PNG image data, 1456 x 720, 8-bit/color RGB, non-interlaced
...
place.jpg
...
place.jpg
[1]
...
[2]
[3]
...
[4]
...
place.jpg

### analysis: INAH

designation ( Zona Arqueológica de Iglesia Vieja ) into lowercase ASCII snake_case produces the required component: . Figure 4 (The Sanctuary Behind the Lens): Architectural view of the monumental Zoque stepped granite masonry and central ramp at Zona Arqueológica de Iglesia Vieja — the primary attraction standing directly at the observer's back while the camera framed the open clearing.

**Expected:** site_name
...
zona_arqueologica_de_iglesia_vieja

### analysis: Clearing”

Searching the cropped megalithic wall from Figure 3A matches a Google Street View 360° Photo Sphere at Zona Arqueológica de Iglesia Vieja ( ), pinned on Google Maps at ( ). The riddle's dialogue explains why the raw Google Maps pin coordinate is one grid square off from the final answer: the screenshot is framed at a compass heading of (North-Northwest) looking out across the clearing. Rotating 180° to (South-Southeast — “Look away from the clearing”) turns directly toward the megalithic ruin at

**Expected:** panoid:
...
CAoSLEFGMVFpcE1Rckd1aGpTaUlBbmI4U0xFdkFDTjRYN2xISzdTeDJCeU1lWlZI
...
16.1297539, -93.7451699
///amazes.communes.hairier
...
place.jpg
348.82°
...
168.82°
...
168.82°
16.1297539,
...
-93.7451699
16.129730, -93.745132

### analysis: NNW

clearing view versus the 180° reversal ( SSE) toward the megalithic structure at the observer's back. (B) The 3m × 3m What3Words grid around showing the 1-square South-East step to .

**Expected:** 348.82°
...
168.82°
...
///amazes.communes.hairier
...
///squeaked.flinches.overlarge

### flag_recovery: Step 4: What3Words Grid Verification Produces the Final Flag

Converting the surrounding 3m × 3m squares via Grid Reference Finder confirms the exact What3Words address at the observer's South-East offset: Grid Position / Role WGS84 Coordinates Offset from What3Words Address ( Grid Reference ( ) Pin Finder ) Google Maps Photo Sphere Pin (Center)

**Expected:** Lat, Long
...
16.1297539,
0m N, 0m E
///amazes.communes.hairier
...
-93.7451699

### analysis: 1 Square South (

)

**Expected:** 180°
16.1297269,
3m S, 0m E
///tamed.reassuring.scorch
-93.7451699

### analysis: 1 Square East (

) Observer Spot ( SE, Away from (Target) Clearing) Combining the normalized site name ( ) with the resolved 3-word address ( ) completes the flag: . 4

**Expected:** 90°
16.1297539,
0m S, 3m E
///revisits.dazzled.PlayStation
-93.7451419
...
~168°
16.1297300,
3m S, 3m E
///squeaked.flinches.overlarge
...
-93.7451320
...
zona_arqueologica_de_iglesia_vieja
...
squeaked.flinches.overlarge
...
<REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `OSINT/The Reason for the Photograph/The Reason for the Photograph.pdf`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/OSINT/The%20Reason%20for%20the%20Photograph/The%20Reason%20for%20the%20Photograph.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
