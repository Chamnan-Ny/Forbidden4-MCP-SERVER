# Intro

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D6E52717459EA83D`
> Repository: Dvd848/CTFs
> Original path: 2020_Hoshen_NewYear/Intro.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Hoshen_NewYear/Intro.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** 2020 Hoshen NewYear
**Difficulty:** 

## Description

Public 2020 hoshen newyear write-up for Intro.

## Concept

Public 2020 hoshen newyear write-up for Intro.

## Objective

Reproduce the documented solution for Intro and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, file, cyberchef

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** root@kali:/media/sf_CTFs/hoshen/intro# python3 -m youtube_dl --extract-audio --audio-format wav https://youtu.be/KdBf-wvEaCM -o "%(id)s.%(ext)s"
[youtube] KdBf-wvEaCM: Downloading webpage
[download] Destination: KdBf-wvEaCM.m4a
[download] 100% of 1.91MiB in 00:00
[ffmpeg] Correcting container in "KdBf-wvEaCM.m4a"
[ffmpeg] Destination: KdBf-wvEaCM.wav
Deleting original file KdBf-wvEaCM.m4a (pass -k to keep)

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** root@kali:/media/sf_CTFs/hoshen/intro# sox KdBf-wvEaCM.wav -n spectrogram

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
root@kali:/media/sf_CTFs/hoshen/intro# export NODE_PATH=$(npm root --quiet -g)
root@kali:/media/sf_CTFs/hoshen/intro# node
const chef = require("cyberchef");
undefined
chef.fromMorseCode(".---- ..--- ----. .-.-.- ..--- .---- ...-- .-.-.- ...-- ..--- .-.-.- ..--- -----").toString()
'{target_ip}'
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Hoshen_NewYear/Intro.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Hoshen_NewYear/Intro.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
