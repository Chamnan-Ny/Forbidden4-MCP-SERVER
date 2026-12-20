# Special (Misc, 405p, 58 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7A5AD69DAFC2FFFA`
> Repository: p4-team/ctf
> Original path: 2017-09-17-ekoparty/special_misc/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/special_misc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2017 09 17 Ekoparty
**Difficulty:** 

## Description

Public 2017 09 17 ekoparty write-up for Special (Misc, 405p, 58 solved).

## Concept

Public 2017 09 17 ekoparty write-up for Special (Misc, 405p, 58 solved).

## Objective

Reproduce the documented solution for Special (Misc, 405p, 58 solved) and recover the flag.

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

**Expected:** You will find a special path where the answer lies.

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
"".join([chr(int(c,16)) for c in '37 39 37 33 36 31 36 35 37 30 35 66 37 39 37 33 36 31 36 35'.split()]).decode("hex")[::-1]
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-09-17-ekoparty/special_misc/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-09-17-ekoparty/special_misc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
