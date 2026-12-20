# EZRSA

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D8B22CF125142C29`
> Repository: maple3142/My-CTF-Challenges
> Original path: HITCON CTF 2023/EZRSA/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/EZRSA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** HITCON CTF 2023
**Difficulty:** 

## Description

I am out of ideas, so why not just make a challenge from a random paper.

## Concept

I am out of ideas, so why not just make a challenge from a random paper.

## Objective

Reproduce the documented solution for EZRSA and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Alternative solution factor $n$

## Tools

sage

## Phases

### exploitation: Solution

Perform the documented Solution step.

### exploitation: Alternative solution factor $n$

@Neobeo: it's the same as this, but you don't need e for part 4. construct a random (cx, cy), then decrypt it via oracle and via the known d. these two plaintexts will be the same mods p and q with probability 1/4 each so you can factorise, and thus sum of squares, and thus create phi withotu e link to the Discord message

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `HITCON CTF 2023/EZRSA/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/HITCON%20CTF%202023/EZRSA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
