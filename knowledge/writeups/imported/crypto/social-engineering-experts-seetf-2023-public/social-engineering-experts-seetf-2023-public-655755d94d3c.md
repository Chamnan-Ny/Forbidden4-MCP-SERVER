# Shard

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62B6A98FD643D4B4`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/shard/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/shard/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

I overheard Alice sharing a flag with Bob, but it was encrypted.

## Concept

I overheard Alice sharing a flag with Bob, but it was encrypted.

## Objective

Reproduce the documented solution for Shard and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

1. First we use hint to identify all possible values of isqrt(p); there are only 7 possible values if we assume wlog that p < q. 2. Use Coppersmith to extend it to a full value of p. Since we're at the limit of the Coppersmith, we will need to brute-force a few bits. 3. Once p and q are recovered, we need to solve the DLOG problem. We use n-adic numbers to solve it mod $2^{2048} \approx 3^{1292}$. 4. This is not sufficient to reach $3^{1337} \approx 2^{2119}$, but fortunately both p-1 and q-1 ha

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/shard/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/shard/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
