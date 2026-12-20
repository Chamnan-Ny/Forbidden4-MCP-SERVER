# repetitions

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0918A1F461645AAB`
> Repository: snwau/picoCTF-2023-Writeup
> Original path: General Skills/repetitions/repetitions.md
> Source: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/General%20Skills/repetitions/repetitions.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

100 points Category: General Skills Tags : #base64

## Concept

100 points Category: General Skills Tags : #base64

## Objective

Reproduce the documented solution for repetitions and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file

## Phases

### exploitation: Solution

During the CTF event I solved this challenge manually by chaining up the decodes in a manual fashion, which works when the number of repetitions is low (6 in this case) : $ base64 -d enc_flag | base64 -d | base64 -d | base64 -d | base64 -d | base64 -d <REDACTED_FLAG> Where the actual flag value redacted for the purposes of this write up. However for situations that may utilise higher orders of repetitions, a simply bash script to loop until solved, or base64 decode fails would

## Source

- Repository: `snwau/picoCTF-2023-Writeup`
- Path: `General Skills/repetitions/repetitions.md`
- Commit: `a0564b2c6a2df9d4aee70d9b635f44655a367300`
- URL: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/General%20Skills/repetitions/repetitions.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
