# 03 — One Day...-AMRRISH ROSHAN

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02FCF896F84FE6DE`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 03-one-day.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/03-one-day.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `lsb_extraction`
**Platform:** Unknown
**Difficulty:** easy

## Description

One day, you'll find what's hidden. Today might be that day. A steganography challenge with a PNG image. The title and description hint at patience and careful observation — something is hidden, and it's up to you to find it.

## Concept

One day, you'll find what's hidden. Today might be that day. A steganography challenge with a PNG image. The title and description hint at patience and careful observation — something is hidden, and it's up to you to find it.

## Objective

Reproduce the documented solution for 03 — One Day...-AMRRISH ROSHAN and recover the flag.

## Prerequisites

- exiftool — metadata extraction strings — printable string scan file — file type identification

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2 — File Type Confirmation
- Step 3 — Metadata Extraction with exiftool
- Step 3 — Metadata Extraction with exiftool (command 2)
- Step 4 — Verify with strings

## Tools

strings, file, binwalk, exiftool, steghide, zsteg, audacity

## Phases

### analysis: Step 2 — File Type Confirmation

Confirmed it's a legitimate PNG, not a renamed archive or other format.

```bash
file image.png
image.png: PNG image data, [dimensions], 8-bit/color RGBA, non-interlaced
```

### exfiltration: Step 3 — Metadata Extraction with exiftool

The first tool to reach for in any image steganography challenge: Key output fields to examine: Comment — frequently used to hide flags Artist / Author Description / ImageDescription Copyright UserComment XMP fields The flag was found directly in the metadata comment field:

```bash
exiftool image.png
```

### exfiltration: Step 3 — Metadata Extraction with exiftool (command 2)

The first tool to reach for in any image steganography challenge: Key output fields to examine: Comment — frequently used to hide flags Artist / Author Description / ImageDescription Copyright UserComment XMP fields The flag was found directly in the metadata comment field:

Documented artifact:
Comment: <REDACTED_FLAG>

### analysis: Step 4 — Verify with strings

Cross-verified with: The same flag string appeared in the output.

```bash
strings image.png | grep -i "heist\|day\|ctf\|flag\|0day"
```

**Expected:** output.

### recon: Full Recon Checklist (for completeness)

Even though the flag was found at Step 3, here's the full methodology for image steganography challenges:

```bash
# 1. Identify file
file image.png

# 2. Metadata
exiftool image.png

# 3. Printable strings
strings image.png

# 4. Embedded files / archives
binwalk image.png
binwalk -e image.png   # extract if found

# 5. LSB steganography (PNG)
zsteg image.png
zsteg -a image.png     # all bit planes

# 6. Steghide (JPEG primarily, but worth trying)
steghide extract -sf image.png

# 7. Spectrogram analysis (if audio is embedded or if visual patterns)
# Open in Audacity or SonicVisualiser

# 8. Colour plane analysis
stegsolve image.png    # GUI tool — cycle through bit planes
```

## Lessons Learned

- The golden rule of steganography challenges: always check metadata before doing anything complex.
- EXIF data is the fastest, lowest-effort hiding spot for challenge authors — and the first thing solvers should examine.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `03-one-day.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/03-one-day.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
