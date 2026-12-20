# Sharif University Quals CTF 2014: Hear with your Eyes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BECE8CCFF98C778`
> Repository: ctfs/write-ups-2014
> Original path: su-ctf-quals-2014/hear_with_your_eyes/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/hear_with_your_eyes/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** Su CTF Quals 2014
**Difficulty:** 

## Description

We are given a WAVE audio file, sound.wav: The title says to "hear with your eyes", so we use audacity to look at the spectrum of frequencies in that file using the spectogram feature. And we get the flag <REDACTED_HASH>:

## Concept

We are given a WAVE audio file, sound.wav: The title says to "hear with your eyes", so we use audacity to look at the spectrum of frequencies in that file using the spectogram feature. And we get the flag <REDACTED_HASH>:

## Objective

Reproduce the documented solution for Sharif University Quals CTF 2014: Hear with your Eyes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file, audacity

## Phases

### analysis: Write-up

We are given a WAVE audio file, sound.wav: The title says to "hear with your eyes", so we use audacity to look at the spectrum of frequencies in that file using the spectogram feature. And we get the flag <REDACTED_HASH>:

```bash
file sound.wav
sound.wav: RIFF (little-endian) data, WAVE audio, Microsoft PCM, 16 bit, stereo 44100 Hz
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `su-ctf-quals-2014/hear_with_your_eyes/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/su-ctf-quals-2014/hear_with_your_eyes/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
