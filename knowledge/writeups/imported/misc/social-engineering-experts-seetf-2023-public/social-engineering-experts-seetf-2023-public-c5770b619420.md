# Another PyJail

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABC3CB9811309F57`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/misc/another-pyjail/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/another-pyjail/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Public seetf 2023 public write-up for Another PyJail.

## Concept

Public seetf 2023 public write-up for Another PyJail.

## Objective

Reproduce the documented solution for Another PyJail and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Deployment

## Tools

docker

## Phases

### analysis: Deployment

At the src directory, run

```bash
docker build -t chal-another-pyjail .
docker run -d -p "0.0.0.0::1337" -h "chal-another-pyjail" --name="chal-another-pyjail" chal-another-pyjail
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/misc/another-pyjail/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/misc/another-pyjail/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
