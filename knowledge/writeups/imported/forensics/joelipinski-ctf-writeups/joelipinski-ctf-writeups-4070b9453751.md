# SANS Holiday Hack Challenge '25

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7E3A02E320E2D7D9`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/SANS Holiday Hack Challenge '25/Retro Recovery.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Retro%20Recovery.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Concept

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Objective

Reproduce the documented solution for SANS Holiday Hack Challenge '25 and recover the flag.

## Prerequisites

- Operating System: Kali / macOS Tools Used: #strings, #base64, #pcjs

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Running `strings
- Decoding the Base64 String

## Tools

strings, file

## Phases

### analysis: Running `strings`

Important note: Mounting the image on macOS modified the file, removing some strings. The image must be analyzed on Linux or inspected directly with strings without mounting to preserve data integrity. Interesting Discoveries: A Base64-encoded string near the title card area of the image

```bash
strings floppy.img
```

### exploitation: Decoding the Base64 String

The Base64 string found in the image was decoded:

```bash
echo "" | base64 -d
```

## Lessons Learned

- macOS filesystem mounting can alter disk images: macOS may write hidden files (.DS_Store, spotlight indexes, etc.) or modify existing data when mounting foreign filesystem images. Always analyze disk images on Linux or use read-only mount flags (-o ro) to preserve forensic integrity.
- strings is a first-pass forensic tool: Running strings on a binary or disk image quickly surfaces human-readable data that might otherwise require deeper analysis.
- Base64 near title cards: Retro challenges often embed secrets in the data regions of disk images. Looking near known fixed-location data (title screens, headers) is a good heuristic.
- Browser-based emulators for retro forensics: pcjs.org provides a convenient way to run old DOS and Windows environments without setting up a full VM.

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/SANS Holiday Hack Challenge '25/Retro Recovery.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Retro%20Recovery.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
