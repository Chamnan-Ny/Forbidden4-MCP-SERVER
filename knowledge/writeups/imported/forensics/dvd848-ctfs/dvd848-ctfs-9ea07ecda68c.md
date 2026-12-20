# PitchPerfect

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-013D0D3C23FC6649`
> Repository: Dvd848/CTFs
> Original path: 2024_GoogleCTF_BQ/PitchPerfect.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/PitchPerfect.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2024 GoogleCTF BQ
**Difficulty:** 

## Description

My little nephew loves this song -- says there's stuff about it us old-timers just wouldn't get. Not sure what he means. A WAV file, freq_mod_challenge.wav, was attached.

## Concept

My little nephew loves this song -- says there's stuff about it us old-timers just wouldn't get. Not sure what he means. A WAV file, freq_mod_challenge.wav, was attached.

## Objective

Reproduce the documented solution for PitchPerfect and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, exiftool, steghide, audacity

## Phases

### exploitation: Solution

Listening to the WAV file, we hear a short musical segment. Let's start by checking the EXIF information for the file: This is a very big hint, pointing us to this blog post about audio steganography. The blog post details two audio steganography methods: First, by hiding information in the LSB of the audio data, and second, by using "Frequency Modulation based Steganography". Since the WAV file is called freq_mod_challenge.wav (and the description hints towards high frequencies), we'll focus on

```bash
┌──(user@kali3)-[/media/sf_CTFs/google/PitchPerfect]
└─$ steghide extract -sf freq_mod_challenge.wav -p frequency
wrote extracted data to "flag.txt".

┌──(user@kali3)-[/media/sf_CTFs/google/PitchPerfect]
└─$ cat flag.txt
<REDACTED_FLAG>
```

**Expected:** ┌──(user@kali3)-[/media/sf_CTFs/google/PitchPerfect]
└─$ exiftool freq_mod_challenge.wav | grep Comment
Comment                         : "Audio Steganography: The Art of Hiding Secrets Within Earshot - Part 2 of 2"

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_GoogleCTF_BQ/PitchPerfect.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_GoogleCTF_BQ/PitchPerfect.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
