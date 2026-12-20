# The Broken Time Capsule

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7EFE60FF173C0D9`
> Repository: WolvSec/WolvCTF-2026-Challenges-Public
> Original path: Rev/Time Capsule/challenge/README.md
> Source: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Time%20Capsule/challenge/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** WolvCTF 2026 Challenges Public
**Difficulty:** 

## Description

From Rev/Time Capsule/, one directory above this challenge/ folder, run: The script uses Python 3 to generate challenge/dist/backup.tc and Docker to compile the stripped, statically linked executable into challenge/dist/time_capsule. It then creates dis.tar.gz at the challenge root. That archive contains only the two player files, at its top level.

## Concept

From Rev/Time Capsule/, one directory above this challenge/ folder, run: The script uses Python 3 to generate challenge/dist/backup.tc and Docker to compile the stripped, statically linked executable into challenge/dist/time_capsule. It then creates dis.tar.gz at the challenge root. That archive contains only the two player files, at its top level.

## Objective

Reproduce the documented solution for The Broken Time Capsule and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Build
- Run locally

## Tools

python, docker

## Phases

### analysis: Build

From Rev/Time Capsule/, one directory above this challenge/ folder, run: The script uses Python 3 to generate challenge/dist/backup.tc and Docker to compile the stripped, statically linked executable into challenge/dist/time_capsule. It then creates dis.tar.gz at the challenge root. That archive contains only the two player files, at its top level.

```bash
./build.sh
```

### analysis: Run locally

Extract dis.tar.gz, then run the executable with four decimal byte inputs and the backup path: The executable is built for Linux x86-64. The src/ and tools/ directories, organizer flag, and solution/ directory are not included in the player archive.

```bash
./time_capsule     backup.tc
```

## Source

- Repository: `WolvSec/WolvCTF-2026-Challenges-Public`
- Path: `Rev/Time Capsule/challenge/README.md`
- Commit: `e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54`
- URL: https://github.com/WolvSec/WolvCTF-2026-Challenges-Public/blob/e9527b7edfdb1bf93d1f9874d2d8a84be1b3de54/Rev/Time%20Capsule/challenge/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
