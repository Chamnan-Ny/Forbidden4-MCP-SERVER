# color picker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A94451197725A57A`
> Repository: BSidesSF/ctf-2024-release
> Original path: color-picker/solution/README.md
> Source: https://github.com/BSidesSF/ctf-2024-release/blob/cec10dbf504f0ec5d92672fb51f4dc1299cdca73/color-picker/solution/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 2024 Release
**Difficulty:** 

## Description

You need to trigger an error Take the access token from the exception Make a call to the Google Sheets API using the access token to fetch the second sheet which has the flag.

## Concept

You need to trigger an error Take the access token from the exception Make a call to the Google Sheets API using the access token to fetch the second sheet which has the flag.

## Objective

Reproduce the documented solution for color picker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
/color?range_start=aaaaaaaaaaaaaaaaaaa&range_end=C7
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python solution.py https://color-picker-5861f5ad.challenges.bsidessf.net/
```

## Source

- Repository: `BSidesSF/ctf-2024-release`
- Path: `color-picker/solution/README.md`
- Commit: `cec10dbf504f0ec5d92672fb51f4dc1299cdca73`
- URL: https://github.com/BSidesSF/ctf-2024-release/blob/cec10dbf504f0ec5d92672fb51f4dc1299cdca73/color-picker/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
