# SECCON CTF 2014: Reverse it

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D1906264E0848A8F`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/reverse-it/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/reverse-it/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

Let’s take the challenge name literally and reverse the hexadecimal representation of the bytes in the file: The result is a JPEG image that displays a horizontally flipped (“reversed”) version of the flag: The flag is <REDACTED_FLAG>.

## Concept

Let’s take the challenge name literally and reverse the hexadecimal representation of the bytes in the file: The result is a JPEG image that displays a horizontally flipped (“reversed”) version of the flag: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for SECCON CTF 2014: Reverse it and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

Let’s take the challenge name literally and reverse the hexadecimal representation of the bytes in the file: The result is a JPEG image that displays a horizontally flipped (“reversed”) version of the flag: The flag is <REDACTED_FLAG>.

```bash
xxd -p Reverseit | tr -d '\n' | rev | xxd -r -p > reversed

file reversed
reversed: JPEG image data, JFIF standard 1.01
```

**Expected:** The result is a JPEG image that displays a horizontally flipped (“reversed”) version of the flag: The flag is <REDACTED_FLAG>.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/reverse-it/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/reverse-it/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
