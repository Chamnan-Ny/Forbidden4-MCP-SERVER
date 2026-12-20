# Non-neutrality

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4913470F0D51F765`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/non-neutrality/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/non-neutrality/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

My neutral OTPs got destroyed last year; all that's left are the non-neutral ones.

## Concept

My neutral OTPs got destroyed last year; all that's left are the non-neutral ones.

## Objective

Reproduce the documented solution for Non-neutrality and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

This challenge require fairly tight use of probability and statistics. For example, we can immediately learn that the flag must have an even number of set bits just by looking at the parity of all 65536 messages (31114 of them have an even number of set bits, the remaining 34422 have an odd number of set bits). We can make some assumptions about the flag, i.e. that it begins with SEE{, ends with }, and the inner characters are all ASCII. This gives us a strong enough seed to proceed to guess the

**Expected:** gives us a strong enough seed to proceed to guess the remaining bits in a probabilistic way.

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/non-neutrality/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/non-neutrality/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
