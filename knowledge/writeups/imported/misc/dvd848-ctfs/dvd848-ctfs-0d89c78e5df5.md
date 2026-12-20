# FieldStream-X

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A7084C244B66DEB`
> Repository: Dvd848/CTFs
> Original path: 2025_BSidesTLV/FieldStream-X.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_BSidesTLV/FieldStream-X.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** 2025 BSidesTLV
**Difficulty:** 

## Description

A suspicious broadcast resembling low-grade television propaganda was captured by forward-deployed SIGINT assets. The source appears to originate from a contested zone. Command suspects it may contain embedded visual intel from enemy units or field operatives. Your task is to analyze the intercepted transmission and determine what actionable intelligence — if any — is hidden within. A *.wav file was attached, together with the following text file:

## Concept

A suspicious broadcast resembling low-grade television propaganda was captured by forward-deployed SIGINT assets. The source appears to originate from a contested zone. Command suspects it may contain embedded visual intel from enemy units or field operatives. Your task is to analyze the intercepted transmission and determine what actionable intelligence — if any — is hidden within. A *.wav file was attached, together with the following text file:

## Objective

Reproduce the documented solution for FieldStream-X and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

file

## Phases

### exploitation: Solution

The description hints strongly that the WAV file we received is an SSTV Transmission: Slow-Scan Television (SSTV) is a method of transmitting still images over audio channels, originally used by amateur radio operators. Instead of sending video frames, SSTV converts an image into sound tones that represent pixel data line by line. There are several programs to translate the audio to an image, and most of them are horrible. We used RX-SSTV which did a decent job after several attempts: The result

Documented artifact:
Intercept Log #4730-B
Time: 0344Z
Source: teletype

We can clearly hear some Morse, but it feels like a distraction. The other signal... it's a rhythmic, two or more -tone chirp. It sounds less like code and more like an old teletype machine printing data.

https://www.sigidwiki.com

Flag Format: BSidesTLV2025{…} remove the 50...50

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/bsides/FieldStream-X]
└─$ minimodem -a --rx rtty -f spectrum-capture.wav
spectrum-capture.wav: input stream must be 1-channel (not 2)
...
TPXSIDZSTLV2025RF101CTFSPGINT50
50BSIDZSTLV2025RF101CTFSIGINT50
^^^                     ^
...
$ minimodem --rx --baudot --startbits 1 --stopbits 1 -f right.wav 50
### CARRIER 50.00 @ 1590.0 Hz ###
50VVBSIDESTLV2025RF101CTFSIGINT50

### exploitation: Solution (command 2)

The description hints strongly that the WAV file we received is an SSTV Transmission: Slow-Scan Television (SSTV) is a method of transmitting still images over audio channels, originally used by amateur radio operators. Instead of sending video frames, SSTV converts an image into sound tones that represent pixel data line by line. There are several programs to translate the audio to an image, and most of them are horrible. We used RX-SSTV which did a decent job after several attempts: The result

```bash
┌──(user@kali3)-[/media/sf_CTFs/bsides/FieldStream-X]
└─$ minimodem -a --rx rtty -f spectrum-capture.wav
spectrum-capture.wav: input stream must be 1-channel (not 2)

┌──(user@kali3)-[/media/sf_CTFs/bsides/FieldStream-X]
└─$ sox spectrum-capture.wav right.wav remix 2

┌──(user@kali3)-[/media/sf_CTFs/bsides/FieldStream-X]
└─$ minimodem -a --rx rtty --stopbits 1 -f right.wav
### CARRIER 45.45 @ 1590.0 Hz ###
TPXSIDZSTLV2025RF101CTFSPGINT50

### NOCARRIER ndata=129 confidence=5.507 ampl=0.638 bps=45.89 (1.0% fast) ###
### CARRIER 45.45 @ 600.0 Hz ###

### NOCARRIER ndata=1 confidence=3.197 ampl=0.068 bps=45.45 (0.0% fast) ###
### CARRIER 45.45 @ 600.0 Hz ###

### NOCARRIER ndata=1 confidence=7.956 ampl=0.069 bps=45.45 (0.0% fast) ###
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/bsides/FieldStream-X]
└─$ minimodem -a --rx rtty -f spectrum-capture.wav
spectrum-capture.wav: input stream must be 1-channel (not 2)
...
TPXSIDZSTLV2025RF101CTFSPGINT50
50BSIDZSTLV2025RF101CTFSIGINT50
^^^                     ^
...
$ minimodem --rx --baudot --startbits 1 --stopbits 1 -f right.wav 50
### CARRIER 50.00 @ 1590.0 Hz ###
50VVBSIDESTLV2025RF101CTFSIGINT50

## Source

- Repository: `Dvd848/CTFs`
- Path: `2025_BSidesTLV/FieldStream-X.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2025_BSidesTLV/FieldStream-X.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
