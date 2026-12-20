# Dumb challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6E229D33056FC723`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/dumb-chall/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/dumb-chall/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

This sus pigeon wants to prove that an object is ultraviolet in colour, but I'm ultraviolet-blind!

## Concept

This sus pigeon wants to prove that an object is ultraviolet in colour, but I'm ultraviolet-blind!

## Objective

Reproduce the documented solution for Dumb challenge and recover the flag.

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
docker build -t chal-dumb-chall .
docker run -d -p ":1337" --name="chal-dumb-chall" chal-dumb-chall
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/dumb-chall/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/dumb-chall/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
