# three stories

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C747370F2CE3CE6`
> Repository: aymanbenayad/MCSC2026-CTF
> Original path: misc/threestories/solve/README.md
> Source: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/misc/threestories/solve/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** MCSC 2026 CTF
**Difficulty:** 

## Description

Description: "Wrap the flag following the format <REDACTED_FLAG> with stories sorted alphabetically. For example, if you find \"Odyss3y\", \"tHe_hobbit\" and \"Fr4nkenstein\", then the flag would be <REDACTED_FLAG>." The file threestories.png was provided.

## Concept

Description: "Wrap the flag following the format <REDACTED_FLAG> with stories sorted alphabetically. For example, if you find \"Odyss3y\", \"tHe_hobbit\" and \"Fr4nkenstein\", then the flag would be <REDACTED_FLAG>." The file threestories.png was provided.

## Objective

Reproduce the documented solution for three stories and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Writeup

## Tools

strings, file, binwalk, zsteg

## Phases

### analysis: Writeup

We are given a PNG file and the objective is to find three “stories”. Using zsteg reveals two valuable pieces of information: a ZIP file is embedded in the image, and an LSB message states *“The image holds no story”*. This indicates that classic PNG steganography is unnecessary and that we should focus on the embedded ZIP file. We extract the ZIP using binwalk and obtain three files: story1.wav, story2.complex, and story3.wav. Starting with the first story, we have a WAV file. A common first st

**Expected:** reveals two valuable pieces of information: a ZIP file is embedded in the image, and an LSB message states *“The image holds no story”*.

## Source

- Repository: `aymanbenayad/MCSC2026-CTF`
- Path: `misc/threestories/solve/README.md`
- Commit: `5aa8c46c6475c32779b0983423874246b7aa6ff8`
- URL: https://github.com/aymanbenayad/MCSC2026-CTF/blob/5aa8c46c6475c32779b0983423874246b7aa6ff8/misc/threestories/solve/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
