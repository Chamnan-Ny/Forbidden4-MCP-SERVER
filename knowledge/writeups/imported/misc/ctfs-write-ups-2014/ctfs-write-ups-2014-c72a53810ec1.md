# tinyCTF 2014: Test flag, please ignore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-682731E260A9D7D4`
> Repository: ctfs/write-ups-2014
> Original path: tinyctf-2014/test-flag-please-ignore/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/test-flag-please-ignore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Tinyctf 2014
**Difficulty:** 

## Description

Extracting the provided misc10.zip file reveals a text file with the following contents: Since this wasn’t accepted as the solution (and neither was <REDACTED_FLAG>), I tried to hex-decode it: The flag is <REDACTED_FLAG>.

## Concept

Extracting the provided misc10.zip file reveals a text file with the following contents: Since this wasn’t accepted as the solution (and neither was <REDACTED_FLAG>), I tried to hex-decode it: The flag is <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for tinyCTF 2014: Test flag, please ignore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up

## Tools

file

## Phases

### analysis: Write-up

Extracting the provided misc10.zip file reveals a text file with the following contents: Since this wasn’t accepted as the solution (and neither was <REDACTED_FLAG>), I tried to hex-decode it: The flag is <REDACTED_FLAG>.

```bash
xxd -r -p <<< 666c61677b68656c6c6f5f776f726c647d
<REDACTED_FLAG>
```

**Expected:** 666c61677b68656c6c6f5f776f726c647d

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `tinyctf-2014/test-flag-please-ignore/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/tinyctf-2014/test-flag-please-ignore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
