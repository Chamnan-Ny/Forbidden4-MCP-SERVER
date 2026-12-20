# censored

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E8025AAA8875E83B`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/forensics/Censoring/abyss/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/forensics/Censoring/abyss/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Below is an example of one of the raw frames with the pdf visible: We also use a small reference image to detect and align the PDF window inside each frame:

## Concept

Below is an example of one of the raw frames with the pdf visible: We also use a small reference image to detect and align the PDF window inside each frame:

## Objective

Reproduce the documented solution for censored and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract all frames where the PDF window is visible

## Phases

### exfiltration: 1. Extract all frames where the PDF window is visible

I extracted the relevant frames from the video with ffmpeg and saved them into frames/. The pdf started moving around frame ~760-790, so I just saved from frame 760.

```bash
"ffmpeg.exe" -i "CONFIDENTIAL EPT CTF.mov" -vf "select='gte(n,760)'" -vsync vfr frames/%06d.png
```

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/forensics/Censoring/abyss/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/forensics/Censoring/abyss/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
