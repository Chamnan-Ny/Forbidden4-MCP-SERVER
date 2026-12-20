# CTF Forensics - Image Steganography - Steghide Passphrase in JPEG Header Metadata (Saudi/Oman CTF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2BF1AB4526C3682F`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/stego-image.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#steghide-passphrase-in-jpeg-header-metadata-saudioman-ctf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `metadata_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

JPEG file with steghide-embedded payload whose passphrase is hidden in plain ASCII inside the JPEG header/metadata region. Standard tools (exiftool, strings) may miss it if the byte range isn't flagged as a proper EXIF/comment tag, but xxd on the first few hundred bytes reveals the string.

## Concept

Apply the documented Steghide Passphrase in JPEG Header Metadata (Saudi/Oman CTF 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented Steghide Passphrase in JPEG Header Metadata (Saudi/Oman CTF 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- JPEG file with steghide-embedded payload whose passphrase is hidden in plain ASCII inside the JPEG header/metadata region. Standard tools (exiftool, strings) may miss it if the byt
- Steghide Passphrase in JPEG Header Metadata (Saudi/Oman CTF 2019)

## Tools

strings, file, exiftool, steghide

## Phases

### analysis: Recognize Steghide Passphrase in JPEG Header Metadata (Saudi/Oman CTF 2019)

JPEG file with steghide-embedded payload whose passphrase is hidden in plain ASCII inside the JPEG header/metadata region. Standard tools (exiftool, strings) may miss it if the byte range isn't flagged as a proper EXIF/comment tag, but xxd on the first few hundred bytes reveals the string.

### exploitation: Steghide Passphrase in JPEG Header Metadata (Saudi/Oman CTF 2019)

Apply the documented steghide passphrase in jpeg header metadata (saudi/oman ctf 2019) technique with challenge-specific parameters and inspect the result.

```bash
# Scan header for suspicious ASCII
xxd info.jpg | head -20
# 00000010: ffdb 0043 0008 6261 6469 7362 6164 0008  ...C..badisbad..
#                      ^^^^^^^^^^^^^^^^^ passphrase at offset 0x18

# Confirm steghide payload with the passphrase
steghide --info info.jpg       # prompts for passphrase
steghide extract -sf info.jpg -p badisbad
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/stego-image.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/stego-image.md#steghide-passphrase-in-jpeg-header-metadata-saudioman-ctf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
