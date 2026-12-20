# CTFtime.org / Nullcon Goa HackIM 2025 CTF / driving / Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E446EDF9F4BF5D47`
> Repository: url/ctftime-org-d6384684ce
> Original path: https://ctftime.org/writeup/39996
> Source: https://ctftime.org/writeup/39996
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `video_steganography`
**Platform:** Ctftime Org D 6384684 Ce
**Difficulty:** 

## Description

by AKSLEGION781126 / InfoSecIITR Rating: 0 markdown parser here

## Concept

by AKSLEGION781126 / InfoSecIITR Rating: 0 markdown parser here

## Objective

Reproduce the documented solution for CTFtime.org / Nullcon Goa HackIM 2025 CTF / driving / Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, exiftool

## Phases

### exploitation: Solution

On extracting the frames of the video using the frames per second rates of 30 fps we get 387 frames. Also the Artist in the video’s metadata looks like a hint for the challenge. Now on a simple inspection of the frames, one thing that catches our eye is the presence of } in the frame number 383 (indexing from 1). - Then by the Artist hint on inspecting frames on intervals of 10 i.e the following frames, [103,113,123,133,143,153,163,173,183,193,203,213,223,233,243,253,263,273,283,293,303,313,323,

## Source

- Repository: `url/ctftime-org-d6384684ce`
- Path: `https://ctftime.org/writeup/39996`
- Commit: ``
- URL: https://ctftime.org/writeup/39996

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
