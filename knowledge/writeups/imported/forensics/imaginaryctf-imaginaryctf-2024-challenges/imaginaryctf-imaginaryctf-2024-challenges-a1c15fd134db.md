# Sleepy Alarm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A01B40E4B98762F8`
> Repository: ImaginaryCTF/ImaginaryCTF-2024-Challenges
> Original path: Forensics/Sleepy Alarm/readme.md
> Source: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Forensics/Sleepy%20Alarm/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** ImaginaryCTF 2024 Challenges
**Difficulty:** 

## Description

Yuuichi woke up for his school, but the alarm audio seems to have an extra jingle in it. Maybe you can help him uncover the secret? Hint: The flag length, including ictf and enclosing braces, is 39.

## Concept

Yuuichi woke up for his school, but the alarm audio seems to have an extra jingle in it. Maybe you can help him uncover the secret? Hint: The flag length, including ictf and enclosing braces, is 39.

## Objective

Reproduce the documented solution for Sleepy Alarm and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

Easiest way: reverse search "morning_n_breakfast.mp3" to find the audio, and then compare the two signals. Intended way: the audio signal has a very light "jingle" when heard at full volume. FFT analysis also shows an unusual peak at 8kHz. From here, after isolating the 8kHz wave, it appears to have three distinct amplitudes i.e. 2e-3, 5e-3, and 0. The modulating algorithm is Amplitude Shift Keying. 0 amplitude indicates completion of one byte, while 2e-3 and 5e-3 represent 0 and 1 respectively.

**Expected:** shows an unusual peak at 8kHz.

## Source

- Repository: `ImaginaryCTF/ImaginaryCTF-2024-Challenges`
- Path: `Forensics/Sleepy Alarm/readme.md`
- Commit: `21ea0e040638b953f5cc0efca1d900024899a7bc`
- URL: https://github.com/ImaginaryCTF/ImaginaryCTF-2024-Challenges/blob/21ea0e040638b953f5cc0efca1d900024899a7bc/Forensics/Sleepy%20Alarm/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
