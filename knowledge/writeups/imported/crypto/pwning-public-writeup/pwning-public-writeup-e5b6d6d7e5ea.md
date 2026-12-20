# crypto120 randbox

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55FFA9A37923CA4A`
> Repository: pwning/public-writeup
> Original path: 9447ctf2015/crypto120-randbox/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/crypto120-randbox/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

randbox has 10 levels of random simple encryption mechanisms. At the start of each level, we are presented with ciphertext for some random plaintext in hex. We then make plaintext queries and receive responses until we run out of attempts, or our query matches the original plaintext. Apparently by accident, this challenge has a fixed ordering of challenges, it should not be too hard to modify a script to detect the encryption mechanism and adjust accordingly.

## Concept

randbox has 10 levels of random simple encryption mechanisms. At the start of each level, we are presented with ciphertext for some random plaintext in hex. We then make plaintext queries and receive responses until we run out of attempts, or our query matches the original plaintext. Apparently by accident, this challenge has a fixed ordering of challenges, it should not be too hard to modify a script to detect the encryption mechanism and adjust accordingly.

## Objective

Reproduce the documented solution for crypto120 randbox and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

We wrote a Python script for solving this task, it can be found in this folder under solve.py. This script works for the original ordering of tasks, and can fail with 1/2 probability, I didn't bother to fix this during the competition.

## Source

- Repository: `pwning/public-writeup`
- Path: `9447ctf2015/crypto120-randbox/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/9447ctf2015/crypto120-randbox/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
