# footprint

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-869CC0AF86ACE338`
> Repository: TJCSec/tjctf-2025-challenges
> Original path: forensics/footprint/solve.md
> Source: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/forensics/footprint/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Tjctf 2025 Challenges
**Difficulty:** 

## Description

Although the files in the files directory have been deleted, you can get their names from the .DS_Store file. and get the flag: <REDACTED_FLAG>

## Concept

Although the files in the files directory have been deleted, you can get their names from the .DS_Store file. and get the flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for footprint and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python3 parse.py files/.DS_Store > output.txt #after this we see the names are in base64
solve.py"
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
aXNfdXNlZnVsP30gICAgIA -> is_useful?}
dGpjdGZ7ZHNfc3RvcmVfIA -> <REDACTED_FLAG>
```

## Source

- Repository: `TJCSec/tjctf-2025-challenges`
- Path: `forensics/footprint/solve.md`
- Commit: `1dac2f95c76973c01d6931753334cbc63e2aeaef`
- URL: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/forensics/footprint/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
