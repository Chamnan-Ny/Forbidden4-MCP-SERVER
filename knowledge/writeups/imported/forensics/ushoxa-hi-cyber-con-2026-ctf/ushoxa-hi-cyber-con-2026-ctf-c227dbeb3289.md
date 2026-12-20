# Broken Signals

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB5F3C0FA8009EB8`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Forensics/Broken Signals/Broken Signals.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Broken%20Signals/Broken%20Signals.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

1. xxd broken_signal.dat | head -1 shows 00 00 00 00 0d 0a 1a 0a 00 00 00 0d 49 48 44 52 ... Bytes 4–7 (0D 0A 1A 0A) plus an IHDR chunk right after them mark this as a PNG. Only the first 4 bytes of the 8-byte signature have been zeroed. The correct value is 89 50 4E 47 (\x89PNG). 2. Write 89 50 4E 47 back into bytes 0–3. 3. Check that nothing else is damaged: every chunk CRC is valid (IHDR, cHRM, bKGD, tIME, 3× tEXt, IDAT, IEND) IHDR says 400×300, 16-bit RGBA, so the image data should be 300 × (1 + 400×8) = 960,300 bytes. The IDAT inflates to exactly that. 4. Open the repaired image. It reads SIGNAL INTERCEPTED with the flag printed in red below it.

## Concept

1. xxd broken_signal.dat | head -1 shows 00 00 00 00 0d 0a 1a 0a 00 00 00 0d 49 48 44 52 ... Bytes 4–7 (0D 0A 1A 0A) plus an IHDR chunk right after them mark this as a PNG. Only the first 4 bytes of the 8-byte signature have been zeroed. The correct value is 89 50 4E 47 (\x89PNG). 2. Write 89 50 4E 47 back into bytes 0–3. 3. Check that nothing else is damaged: every chunk CRC is valid (IHDR, cHRM, bKGD, tIME, 3× tEXt, IDAT, IEND) IHDR says 400×300, 16-bit RGBA, so the image data should be 300 × (1 + 400×8) = 960,300 bytes. The IDAT inflates to exactly that. 4. Open the repaired image. It reads SIGNAL INTERCEPTED with the flag printed in red below it.

## Objective

Reproduce the documented solution for Broken Signals and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

1. xxd broken_signal.dat | head -1 shows 00 00 00 00 0d 0a 1a 0a 00 00 00 0d 49 48 44 52 ... Bytes 4–7 (0D 0A 1A 0A) plus an IHDR chunk right after them mark this as a PNG. Only the first 4 bytes of the 8-byte signature have been zeroed. The correct value is 89 50 4E 47 (\x89PNG). 2. Write 89 50 4E 47 back into bytes 0–3. 3. Check that nothing else is damaged: every chunk CRC is valid (IHDR, cHRM, bKGD, tIME, 3× tEXt, IDAT, IEND) IHDR says 400×300, 16-bit RGBA, so the image data should be 300 ×

**Expected:** shows 00 00 00 00 0d 0a 1a 0a 00 00 00 0d 49 48 44 52 .

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Forensics/Broken Signals/Broken Signals.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Broken%20Signals/Broken%20Signals.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
