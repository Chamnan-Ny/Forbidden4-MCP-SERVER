# Hard To Write

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-47A37A3CE09FBEB1`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/hard-to-write/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/hard-to-write/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

1. Notice that the cipher is essentially an SPN 1. Plot to DDT of the SBOX to see that it's fucked 2. Notice that there's essentially 12 rounds of SBOX 3. Find a set of differentials trails that cut through 12 rounds 4. Exploit the differentials to recover most of the last round key 5. Bruteforce the rest of the key

## Concept

1. Notice that the cipher is essentially an SPN 1. Plot to DDT of the SBOX to see that it's fucked 2. Notice that there's essentially 12 rounds of SBOX 3. Find a set of differentials trails that cut through 12 rounds 4. Exploit the differentials to recover most of the last round key 5. Bruteforce the rest of the key

## Objective

Reproduce the documented solution for Hard To Write and recover the flag.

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
docker build -t chal-hard-to-write .
docker run -d -p "0.0.0.0::1337" -h "chal-hard-to-write" --name="chal-hard-to-write" chal-hard-to-write
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/hard-to-write/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/hard-to-write/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
