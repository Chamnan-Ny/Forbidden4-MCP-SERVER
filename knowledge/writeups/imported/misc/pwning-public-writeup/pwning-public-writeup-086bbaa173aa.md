# comms phasor2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-88A405261E17D387`
> Repository: pwning/public-writeup
> Original path: hackasat2020/comms-phasor2/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/comms-phasor2/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Hackasat 2020
**Difficulty:** 

## Description

Stunned you figured out that first SDR capture? Time to hack harder to get this flag. We're given a single WAV file, with a sampling rate of 44100 Hz, two channels, 28928 samples long.

## Concept

Stunned you figured out that first SDR capture? Time to hack harder to get this flag. We're given a single WAV file, with a sampling rate of 44100 Hz, two channels, 28928 samples long.

## Objective

Reproduce the documented solution for comms phasor2 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file

## Phases

### exploitation: Solution

The given file has two channels, both of which are signals that look like bits of sine waves pasted together. Clearly, it's some kind of data modulated onto sine waves. From the name of the challenge (Phasors) we can guess it's phase-based encoding (probably phase-shift keying given the abrupt changes in phase), with the two WAV channels representing the I (real) and Q (complex) components of the signal. Plotting the instantaneous I/Q positions across the signal (a constellation diagram) shows f

**Expected:** shows four hotspots, suggesting QPSK modulation.

## Source

- Repository: `pwning/public-writeup`
- Path: `hackasat2020/comms-phasor2/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hackasat2020/comms-phasor2/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
