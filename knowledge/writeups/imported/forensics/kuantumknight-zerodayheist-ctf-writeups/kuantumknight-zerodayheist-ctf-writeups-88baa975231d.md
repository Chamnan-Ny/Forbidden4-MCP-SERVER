# 07 — Sierra's Evidence

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C88C1661A19FA7FB`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 07-sierras-evidence.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/07-sierras-evidence.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

Inspector Sierra received a suspicious photo allegedly taken by one of the robbers. The image itself looked harmless, but important evidence was hidden within the image. Flag Format: 0Day-Heist{...} A PNG image from the crime scene. The challenge description references "metadata" — but the actual hiding technique is a level deeper.

## Concept

Since metadata returned nothing, the next step is pixel-level analysis. PNG files are lossless and commonly used for LSB steganography. The zsteg output revealed hidden text embedded in the least significant bits of the image's colour channels.

## Objective

Reproduce the documented solution for 07 — Sierra's Evidence and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Standard Forensic Enumeration
- Step 2 — LSB Steganography Analysis
- Step 2 — LSB Steganography Analysis (command 2)
- Step 3 — Extract and Verify the Flag

## Tools

strings, file, binwalk, exiftool, zsteg

## Phases

### enumeration: Step 1 — Standard Forensic Enumeration

First-pass enumeration yielded nothing. The challenge description says "metadata tells all" — but this is actually the flag content, not a hint about where to look.

```bash
file evidences.png
evidences.png: PNG image data, [dimensions], 8-bit/color RGB, non-interlaced

exiftool evidences.png
# All standard metadata fields examined
# No flag in Comment, Artist, Description, UserComment, etc.

strings evidences.png | grep -i "heist\|0day\|flag"
# No readable flag in printable strings

binwalk evidences.png
# No embedded archives detected
```

### analysis: Step 2 — LSB Steganography Analysis

Since metadata returned nothing, the next step is pixel-level analysis. PNG files are lossless and commonly used for LSB steganography. The zsteg output revealed hidden text embedded in the least significant bits of the image's colour channels.

```bash
zsteg evidences.png
```

**Expected:** returned nothing, the next step is pixel-level analysis.

### analysis: Step 2 — LSB Steganography Analysis (command 2)

Since metadata returned nothing, the next step is pixel-level analysis. PNG files are lossless and commonly used for LSB steganography. The zsteg output revealed hidden text embedded in the least significant bits of the image's colour channels.

```bash
# For a more thorough scan:
zsteg -a evidences.png
```

**Expected:** returned nothing, the next step is pixel-level analysis.

### flag_recovery: Step 3 — Extract and Verify the Flag

The extracted message:

Documented artifact:
0Day-<REDACTED_FLAG>

### analysis: Deep Dive: PNG Colour Channel LSB

zsteg systematically tests multiple extraction patterns: For each combination, it extracts the bits, assembles them into bytes, and checks if the result looks like ASCII text, UTF-8, or known file signatures.

Documented artifact:
b1,r,lsb,xy  — bit 1 of Red channel, LSB first, row-by-row
b1,g,lsb,xy  — bit 1 of Green channel
b1,b,lsb,xy  — bit 1 of Blue channel
b1,rgb,lsb,xy — bits from R+G+B interleaved
b2,r,lsb,xy  — bit 2 of Red channel
...

## Lessons Learned

- Don't let flag content mislead you — metadata_tells_all inside the flag is the CTF author being cheeky, not a hint.
- When exiftool fails, go pixel-level — the two-step forensics workflow (metadata → LSB) covers the vast majority of PNG steganography challenges.
- zsteg is fast — run it after exiftool fails, before trying more complex tools like stegsolve.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `07-sierras-evidence.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/07-sierras-evidence.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
