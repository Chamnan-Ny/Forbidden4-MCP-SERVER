# Capybara, (forensics)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AA5457E5716E15E8`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: 2023_patriot_ctf/forensics_capybara/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_patriot_ctf/forensics_capybara/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** 2023 Patriot CTF
**Difficulty:** 

## Description

strings gives us the text audio.wavPK so we know we are looking for an audio file hidden in the image. Use binwalk -e to extract the audio.wav file. Listening to the audio it sounds like morse code. Use MorseCode.World to extract the message from the audio recording. 50 43 54 46 7B 64 30 5F 79 30 55 5F 6B 4E 30 57 5F 68 30 57 5F 74 30 5F 52 33 34 44 5F 6D 30 72 35 33 5F 43 30 64 33 3F 7D Use RapidTables to decode the hex for the flag.

## Concept

strings gives us the text audio.wavPK so we know we are looking for an audio file hidden in the image. Use binwalk -e to extract the audio.wav file. Listening to the audio it sounds like morse code. Use MorseCode.World to extract the message from the audio recording. 50 43 54 46 7B 64 30 5F 79 30 55 5F 6B 4E 30 57 5F 68 30 57 5F 74 30 5F 52 33 34 44 5F 6D 30 72 35 33 5F 43 30 64 33 3F 7D Use RapidTables to decode the hex for the flag.

## Objective

Reproduce the documented solution for Capybara, (forensics) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, binwalk

## Phases

### exploitation: Solution

strings gives us the text audio.wavPK so we know we are looking for an audio file hidden in the image. Use binwalk -e to extract the audio.wav file. Listening to the audio it sounds like morse code. Use MorseCode.World to extract the message from the audio recording. 50 43 54 46 7B 64 30 5F 79 30 55 5F 6B 4E 30 57 5F 68 30 57 5F 74 30 5F 52 33 34 44 5F 6D 30 72 35 33 5F 43 30 64 33 3F 7D Use RapidTables to decode the hex for the flag.

**Expected:** gives us the text audio.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `2023_patriot_ctf/forensics_capybara/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/2023_patriot_ctf/forensics_capybara/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
