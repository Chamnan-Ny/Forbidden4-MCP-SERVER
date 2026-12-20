# Constricted

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10053B297A4CF17F`
> Repository: Nautilus-Institute/quals-2022
> Original path: constricted/README.md
> Source: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/constricted/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Quals 2022
**Difficulty:** 

## Description

This script will run the challenge in a docker container with the given input file

## Concept

This script will run the challenge in a docker container with the given input file

## Objective

Reproduce the documented solution for Constricted and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Run
- Build

## Tools

file, docker

## Phases

### analysis: Run

This script will run the challenge in a docker container with the given input file

```bash
cd challenge
./run.sh ./path/to/file.js
```

### analysis: Build

This script will clone and build the Boa crate after applying the challenge patch

```bash
cd challenge
./build_local_copy.sh
```

## Source

- Repository: `Nautilus-Institute/quals-2022`
- Path: `constricted/README.md`
- Commit: `b71ad8a555dea27498fa5173c0489333ddfb9359`
- URL: https://github.com/Nautilus-Institute/quals-2022/blob/b71ad8a555dea27498fa5173c0489333ddfb9359/constricted/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
