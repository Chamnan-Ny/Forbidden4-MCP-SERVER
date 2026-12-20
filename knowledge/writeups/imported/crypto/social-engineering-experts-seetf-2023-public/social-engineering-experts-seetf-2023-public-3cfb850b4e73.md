# Romeo and Juliet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81337DA27D580E57`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/romeo-and-juliet/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/romeo-and-juliet/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Romeo and Juliet have opened a secure channel where they can feel free to say anything they want to each other.

## Concept

Romeo and Juliet have opened a secure channel where they can feel free to say anything they want to each other.

## Objective

Reproduce the documented solution for Romeo and Juliet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

docker

## Phases

### exploitation: Solution

We can learn the two moduli by noticing that -1 gets wrapped to n-1 and so on. In particular, assume m and n are the moduli with m > n. Then if x is the flag, we can learn x^65537 and (n-x)^65537 mod m. We can then take the gcd. This can take about an hour to compute, but we can reduce this to mere seconds by using the half-gcd.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/romeo-and-juliet/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/romeo-and-juliet/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
