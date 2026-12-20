# ASIS Cyber Security Contest Quals 2014: Image

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FE4FA345F2E11334`
> Repository: ctfs/write-ups-2014
> Original path: asis-ctf-quals-2014/image/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/image/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Asis CTF Quals 2014
**Difficulty:** 

## Description

Public asis ctf quals 2014 write-up for ASIS Cyber Security Contest Quals 2014: Image.

## Concept

Public asis ctf quals 2014 write-up for ASIS Cyber Security Contest Quals 2014: Image.

## Objective

Reproduce the documented solution for ASIS Cyber Security Contest Quals 2014: Image and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file joy_50_25b927e48a23a4b41f215303ca988a01
joy_50_25b927e48a23a4b41f215303ca988a01: xz compressed data
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
tar -xv --xz -f joy_50_25b927e48a23a4b41f215303ca988a01
1
x joy_a653520127e5147e0f9cc489ea9d1cf6
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** joy_a653520127e5147e0f9cc489ea9d1cf6: iNES ROM dump, 1x16k PRG, 1x8k CHR, [Horiz.]

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
mv joy_a653520127e5147e0f9cc489ea9d1cf6 joy_a653520127e5147e0f9cc489ea9d1cf6.nes
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `asis-ctf-quals-2014/image/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/asis-ctf-quals-2014/image/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
