# vibe coding

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CB77B8D22DB1A6D`
> Repository: ZeroDay-AGH/cyber-kampus-ctf-25-writeups
> Original path: vibe_coding/README.md
> Source: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/vibe_coding/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

or python will eval() text like that, but comparing it with classic text will return false. can be generated with https://lingojam.com/WeirdTextGenerator

## Concept

or python will eval() text like that, but comparing it with classic text will return false. can be generated with https://lingojam.com/WeirdTextGenerator

## Objective

Reproduce the documented solution for vibe coding and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** 𝔰𝔢𝔠𝔯𝔢𝔱

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** 𝓼𝓮𝓬𝓻𝓮𝓽

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
>>> "secret" == "𝓼𝓮𝓬𝓻𝓮𝓽"
False
>>> eval("𝔭𝔯𝔦𝔫𝔱('𝔵𝔡')")
𝔵𝔡
>>>

## Source

- Repository: `ZeroDay-AGH/cyber-kampus-ctf-25-writeups`
- Path: `vibe_coding/README.md`
- Commit: `a16b35c70c9fa1661f2997019b57770b3cbf17f8`
- URL: https://github.com/ZeroDay-AGH/cyber-kampus-ctf-25-writeups/blob/a16b35c70c9fa1661f2997019b57770b3cbf17f8/vibe_coding/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
