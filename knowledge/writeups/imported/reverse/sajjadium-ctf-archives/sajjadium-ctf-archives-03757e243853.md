# find the chicken

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-378203A016F15601`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/hxp/2020/rev/find-the-chicken/readme.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/hxp/2020/rev/find-the-chicken/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

This may not be possible in docker, since you may need graphical output.

## Concept

This may not be possible in docker, since you may need graphical output.

## Objective

Reproduce the documented solution for find the chicken and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Record your run
- Record file format

## Tools

netcat, file, docker

## Phases

### analysis: Record your run

This may not be possible in docker, since you may need graphical output.

```bash
tas-emulator record filename
```

**Expected:** output.

### analysis: Record file format

The record file is gzipped and can be easily modified for speedrunning. The format is the following:

Documented artifact:
8b little endian: length of input
8b data, set 01 / unset 00
  right
  left
  up
  down
  A
  B
  start
  select

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/hxp/2020/rev/find-the-chicken/readme.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/hxp/2020/rev/find-the-chicken/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
