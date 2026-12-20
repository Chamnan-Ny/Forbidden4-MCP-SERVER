# Semaphore

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2CC1A266164EB427`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/semaphore/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/semaphore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

I'm signing with my flag so you know it's the real deal.

## Concept

I'm signing with my flag so you know it's the real deal.

## Objective

Reproduce the documented solution for Semaphore and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

First we need to obtain the public key. We cannot do this from a single signature since the hash is also unknown, but if we have two signatures with the same hash, then we can solve the linear equation with two unknowns (the unknowns here being the hash and the public key). We know the flag hex begins with 534545, so we have some same hashes there already. Once we have the public key, we can separate the signatures into groups of 16 different hashes, each corresponding to a different base-16 dig

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/semaphore/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/semaphore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
