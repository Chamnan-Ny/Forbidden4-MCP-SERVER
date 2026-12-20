# Whistle (Fischietto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BCB7E62804931F58`
> Repository: AnouarVision/ctf-writeups
> Original path: ITSCyberGame/Girone_2026/1a_Giornata/Misc/Fischietto/writeup-en.md
> Source: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/1a_Giornata/Misc/Fischietto/writeup-en.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

This image may look random, but it contains many meanings and memories from the past... and maybe a flag. Note: The flag format is always <REDACTED_FLAG>. Everything except the first letter is lowercase.

## Concept

zsteg reveals two hidden things inside the file: Two discoveries: 1. LSB steganography in the RGB channel reveals the first part of the flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Whistle (Fischietto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — File identification
- Step 2 — Analysis with zsteg
- Step 3 — Extracting the WAV file

## Tools

python, file, zsteg

## Phases

### analysis: Step 1 — File identification

The provided file has a .pdf extension, but the file command shows it's actually a PNG: It was renamed to challenge_4.png for further analysis.

```bash
file challenge_4.pdf
challenge_4.pdf: PNG image data, 886 x 888, 8-bit/color RGBA, non-interlaced
```

**Expected:** shows it's actually a PNG: It was renamed to challenge_4.

### analysis: Step 2 — Analysis with zsteg

zsteg reveals two hidden things inside the file: Two discoveries: 1. LSB steganography in the RGB channel reveals the first part of the flag: <REDACTED_FLAG>

```bash
zsteg challenge_4.png
[?] 66804 bytes of extra data after image end (IEND), offset = 0x600ea
extradata:0   .. file: RIFF (little-endian) data, WAVE audio, Microsoft PCM, 8 bit, mono 8000 Hz

b1,rgb,lsb,xy .. text: "<REDACTED_FLAG>
the rest of the flag is in this video!!! : https://www.youtube.com/watch?v=Z3J_MCbwaJ0"
```

**Expected:** reveals two hidden things inside the file: Two discoveries: 1.

### exfiltration: Step 3 — Extracting the WAV file

Search for the RIFF signature inside the PNG and extract everything from that offset:

```python
python3 -c "
with open('challenge_4.png', 'rb') as f:
    data = f.read()
riff = data.find(b'RIFF')
with open('hidden.wav', 'wb') as f:
    f.write(data[riff:])
print('WAV extracted, size:', len(data[riff:]))
"
# WAV extracted, size: 66804
```

## Source

- Repository: `AnouarVision/ctf-writeups`
- Path: `ITSCyberGame/Girone_2026/1a_Giornata/Misc/Fischietto/writeup-en.md`
- Commit: `dff6609cbff33e8f116a5157790641860c4357a0`
- URL: https://github.com/AnouarVision/ctf-writeups/blob/dff6609cbff33e8f116a5157790641860c4357a0/ITSCyberGame/Girone_2026/1a_Giornata/Misc/Fischietto/writeup-en.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
