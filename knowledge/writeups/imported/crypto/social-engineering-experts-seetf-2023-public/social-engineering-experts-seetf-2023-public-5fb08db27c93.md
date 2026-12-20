# Qskates

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB4904B9ECF0E02D`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/crypto/Qskates/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/Qskates/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

1. This is basically Quantum Key Distribution using the BB84 Protocol 2. Perform an Intercept and Resend attack (https://en.wikipedia.org/wiki/Quantum_key_distribution#Attacks_and_security_proofs) to side channel and derive Bob's bases 3. From Bob's bases, deriving the key is trivial 4. Decrypt the AES with the key and provided iv to obtain the flag

## Concept

1. This is basically Quantum Key Distribution using the BB84 Protocol 2. Perform an Intercept and Resend attack (https://en.wikipedia.org/wiki/Quantum_key_distribution#Attacks_and_security_proofs) to side channel and derive Bob's bases 3. From Bob's bases, deriving the key is trivial 4. Decrypt the AES with the key and provided iv to obtain the flag

## Objective

Reproduce the documented solution for Qskates and recover the flag.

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
docker build -t Qskates .
docker run -p OUTER_PORT:INNER_PORT -d -t Qskates
```

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/crypto/Qskates/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/crypto/Qskates/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
