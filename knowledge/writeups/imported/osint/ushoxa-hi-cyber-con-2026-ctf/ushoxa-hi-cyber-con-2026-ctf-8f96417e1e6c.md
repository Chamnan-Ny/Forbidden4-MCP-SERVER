# CTF Challenge Writeup — Shadow Identity (hiCTF)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B43087286E8FCD5`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: OSINT/Shadow Identity/Shadow Identity.pdf
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/OSINT/Shadow%20Identity/Shadow%20Identity.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Target Identification & Digital Evidence Analysis • Archive SHA-256: d5ad9fe2781bd6f933b6c7d1e9480c1ef80f3dab1c55819016be9271c521afae

## Concept

Target Identification & Digital Evidence Analysis • Archive SHA-256: d5ad9fe2781bd6f933b6c7d1e9480c1ef80f3dab1c55819016be9271c521afae

## Objective

Reproduce the documented solution for CTF Challenge Writeup — Shadow Identity (hiCTF) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Executive Summary & Solved Flag Candidates
- 2. Phase 1: Archive Integrity & Binary Forensics Triage
- ZIP
- RGB

## Tools

file

## Phases

### flag_recovery: 1. Executive Summary & Solved Flag Candidates

During an intelligence operation, a single photograph ( ) was extracted from a suspect archive ( ). Forensic verification confirmed that the JPEG file had all EXIF metadata stripped and contained zero appended bytes or steganographic payloads. Visual intelligence and open-source intelligence (OSINT) analysis identified the subject as Jihan Mohin Dimack (also transliterated on her official international contestant profile as Jihan Mohin Dimachk , and widely known by her two-part stage name Jihan

**Expected:** miss_grand.jpeg
shadow-
...
identity.zip
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>

### analysis: 2. Phase 1: Archive Integrity & Binary Forensics Triage

Before conducting OSINT attribution, standard CTF forensic checks were executed on the provided archive and its extracted payload to verify file integrity and rule out hidden steganographic channels or file overlays. Artifact Filename Size File Verified SHA-256 Digest (Bytes) Format & Geometry 63,218

**Expected:** shadow-
...
identity.zip
miss_grand.jpeg

### analysis: ZIP

Archive (1 file entry) 63,052

**Expected:** shadow-
d5ad9fe2781bd6f933b6c7d1e9480c1ef80f3dab1c55819016be9271c521afae
...
identity.zip

### analysis: RGB

Metadata & EXIF Inspection: Parsing the JPEG binary structure revealed only standard baseline segments: , , , , four Huffman tables totaling 190 bytes, and starting at byte offset . No or comment markers exist. 1 EOF Overlay Check: The JPEG End of Image marker ( ) resides at byte offset out of total bytes, confirming exactly

**Expected:** SOI
...
(0xFFD8)
APP0/JFIF (0xFFE0, 16 bytes)
DQT (0xFFDB, 132 bytes)
SOF0 (0xFFC0, 17 bytes)
DHT
...
(0xFFC4)
SOS (0xFFDA)
363
APP1 (EXIF/XMP)
...
COM (0xFFFE)
...
0xFFD9
63,050
63,052

### analysis: 0 trailing bytes

after . Figure 1: Target subject portrait crop alongside the binary JPEG segment layout of miss_grand.jpeg (confirming stripped EXIF metadata and zero trailing overlay bytes).

**Expected:** EOI

### analysis: 3. Phase 2: Visual Intelligence & Landmark Breakdown

Inspecting the visual composition of reveals a promotional pageant poster containing four explicit geographical and institutional clues that pinpoint both the exact title and the specific Tanzanian region represented by the subject: ROI #1 — National Flag of Tanzania (Upper Left): A waving flag featuring a green upper-left triangle, a light-blue lower-right triangle, and a central black diagonal band fimbriated by yellow stripes, uniquely identifying the United Republic of Tanzania. ROI #2 — Mou

**Expected:** miss_grand.jpeg
...
MISS GRAND TANZANIA 2026

### flag_recovery: Final Flag Construction

Converting the subject's full name to lowercase and replacing spaces with underscores in accordance with yields: 3-Part Full Name (Standard Spelling): 3-Part Full Name (Lebanese Surname Transliteration): 2-Part Common Name: 3

**Expected:** <REDACTED_FLAG>
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `OSINT/Shadow Identity/Shadow Identity.pdf`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/OSINT/Shadow%20Identity/Shadow%20Identity.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
