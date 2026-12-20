# Low-Tide Ledger — OSINT & Digital Forensics CTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD394E7697AF098B`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: OSINT/Low Tide Ledger/Low Tide Ledger.pdf
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/OSINT/Low%20Tide%20Ledger/Low%20Tide%20Ledger.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Low-Tide Ledger combines open -source intelligence (OSINT), historical satellite chronology, coastal , and street-level 360° interior photogrammetry. The challenge provides an undated engineering analysis transcript between two speakers ( Imani and Dayo ) alongside an archive named containing a single apartment interior photograph ( ). The objective is to identify five sequential —the reclaimed land project, parent metropolis, country, real estate agency, and exact parameters apartment floor /door designation—formatted as . Flag Field Resolved Token Primary Verification & Grounding Development Land reclamation project off Victoria Island initiated in early (or

## Concept

Low-Tide Ledger combines open -source intelligence (OSINT), historical satellite chronology, coastal , and street-level 360° interior photogrammetry. The challenge provides an undated engineering analysis transcript between two speakers ( Imani and Dayo ) alongside an archive named containing a single apartment interior photograph ( ). The objective is to identify five sequential —the reclaimed land project, parent metropolis, country, real estate agency, and exact parameters apartment floor /door designation—formatted as . Flag Field Resolved Token Primary Verification & Grounding Development Land reclamation project off Victoria Island initiated in early (or

## Objective

The intercepted call contains four distinct geospatial and chronological constraints that eliminate candidate reclamation sites in the Persian Gulf , East Asia, and Europe, converging uniquely on Eko . Atlantic City in Lagos, Nigeria "Imani: You always ask how I sleep this close to the water. I don't. I count. The summer Athens lit its flame, the ground under this carpet was still open sea, and it stayed that way for years. I checked from orbit. Orbit doesn't flatter. Dayo: So it's Dubai. It's always Dubai. 1 Imani: Dubai wouldn't let me face the Atlantic. My clock matches Paris in winter and ignores the summer. That is true of more places than you'd like. Rule out the cheap ones before you

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Executive Summary & Challenge Metadata
- 2008 over the former Bar Beach, armored by 100,000 five
- +1 (WAT)
- (SHA

## Tools

file

## Phases

### analysis: 1. Executive Summary & Challenge Metadata

Low-Tide Ledger combines open -source intelligence (OSINT), historical satellite chronology, coastal , and street-level 360° interior photogrammetry. The challenge provides an undated engineering analysis transcript between two speakers ( Imani and Dayo ) alongside an archive named containing a single apartment interior photograph ( ). The objective is to identify five sequential —the reclaimed land project, parent metropolis, country, real estate agency, and exact parameters apartment floor /do

**Expected:** low-tide-ledger.zip
...
room.jpg
...
<REDACTED_FLAG>
...
Eko-Atlantic

### analysis: 2008 over the former Bar Beach, armored by 100,000 five-

) ( ). ton concrete blocks Eko Atlantic Official Portal City Coastal metropolis in West Africa operating on UTC

**Expected:** Eko-Atlantic-
...
City

### analysis: +1 (WAT)

round, matching Paris winter time (CET) while ignoring year summer daylight saving transitions . , bordering the Gulf of Guinea on Country Federal Republic of Nigeria the Atlantic Ocean . let office pinned directly Agency Real estate brokerage and short inside Eko Pearl Towers on Google Maps ( Nairahomes Realty Listing ). Room Verified via the transparent acrylic wall plate beside the open apartment entrance door in the

**Expected:** Lagos
...
Nigeria
...
Nairahomes-Realty
...
3C

### analysis: (SHA-

256: ) and its extracted file (944,256 bytes) to verify whether steganographic payloads or EXIF GPS tags are present. Figure 1: Raw evidence image room.jpg (1246 × 832, 8-bit/color RGBA PNG) extracted from low-tide-ledger.zip. 2 ( ) Binary chunk parsing confirms that is actually a lossless

**Expected:** low-tide-ledger.zip
...
6b3cef6e7cfef60459036b216bce5de10d9d25773b4f571604a4730246e591f2
...
room.jpg

### analysis: RGBA

containing only standard , , , , fifteen streams , and with zero trailing bytes after . Because all metadata was stripped prior to distribution, the image serves purely as a visual OSINT target , guided by the final exchange in the transcript: "Dayo: And who gave you the keys? Imani: Not a hotel. A small office that sells homes, tucked inside a cluster of towers named for five gems that never touched an oyster. Find the office. Then find my room the way you'd find a bad memory: by the furniture.

**Expected:** room.jpg
1246 × 832
...
IHDR
sRGB
gAMA
pHYs
IDAT
IEND
...
IEND

### analysis: ONYEOMADESIGN

. Sphere #1 matches Lagos pixel -for-pixel. , , , and (Tower B), but Platinum Eko Homes Real Estate Rental Features units Agency uploaded photos show grey tufted dining chairs or , -wood slat media walls that do not Eko Pearl Towers renovated dark Lagos match . shaped fabric sofa Katotowers LXG & Serviced Apartment Uploaded gallery shows a beige L Services 5B Tower B, Eko Pearl with blue LED tray lighting and a balcony air -hockey Towers table ; no match to . HEYCH @ Eko Pearl Hotel / Serviced C

**Expected:** room.jpg
...
2B
3C
5C
31B
...
room.jpg
...
room.jpg

### analysis: FIRE HOSE REEL

cabinet shows the apartment 's wooden entrance door standing wide open into the living room. Zooming into the corridor wall immediately to the right of the open wooden door frame (directly above the corridor ) reveals a standoff-mounted transparent acrylic door plate bearing the curved Eko rocker light switch Pearl wave emblem and the bold alphanumeric designation (Floor , Door ). 4 Figure 3: (A) Spatial topology of the ONYEOMADESIGN 360° virtual tour on Nairahomes Realty connecting the /Dining

**Expected:** 3C
3
C

### flag_recovery: Final Flag Assembly & Alternative Grader Variants

(alongside Combining all five verified tokens with hyphens replacing spaces yields the complete flag minor naming variants for the development and agency fields ): Primary Flag: Full Project Name Variant: Short Agency Variant: 5

**Expected:** <REDACTED_FLAG>
...
<REDACTED_FLAG>
...
<REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `OSINT/Low Tide Ledger/Low Tide Ledger.pdf`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/OSINT/Low%20Tide%20Ledger/Low%20Tide%20Ledger.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
