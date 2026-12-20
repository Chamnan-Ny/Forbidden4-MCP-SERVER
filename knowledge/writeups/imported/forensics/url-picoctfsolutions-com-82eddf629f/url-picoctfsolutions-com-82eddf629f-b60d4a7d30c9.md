# m00nwalk picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-549A6974C48E009A`
> Repository: url/picoctfsolutions-com-82eddf629f
> Original path: https://picoctfsolutions.com/picoctf-2019-m00nwalk
> Source: https://picoctfsolutions.com/picoctf-2019-m00nwalk
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `disk_forensics`
**Platform:** picoCTF
**Difficulty:** 

## Description

Find the flag in the audio file. This is an SSTV transmission. Setup Download the audio file. bash

## Concept

Find the flag in the audio file. This is an SSTV transmission. Setup Download the audio file. bash

## Objective

Reproduce the documented solution for m00nwalk picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

wget, python, strings, file, zsteg, audacity

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Identify the SSTV signalObservationThe description calls the file an SSTV transmission, and the name 'm00nwalk' nods to Apollo. The first move is to play the WAV and confirm the characteristic SSTV chirp.Play the audio file. You will hear the characteristic chirp and tone sequence of an SSTV (Slow Scan Television) transmission. The audio encodes an image by mapping pixel brightness values to audio fr

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-82eddf629f`
- Path: `https://picoctfsolutions.com/picoctf-2019-m00nwalk`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-m00nwalk

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
