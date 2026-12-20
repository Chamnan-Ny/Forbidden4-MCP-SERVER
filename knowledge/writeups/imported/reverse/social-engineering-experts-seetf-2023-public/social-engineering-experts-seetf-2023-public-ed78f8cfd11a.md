# Woodchecker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C75BDE74DA0176B4`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/re/woodchecker/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/woodchecker/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

Entering the realm of the Woodpecker's Nest, you discover that the Woodpecker is nothing more than a low-level drone that only knows four instructions. Decode the enigmatic instructions and unveil the secrets that soar beyond the skies.

## Concept

Entering the realm of the Woodpecker's Nest, you discover that the Woodpecker is nothing more than a low-level drone that only knows four instructions. Decode the enigmatic instructions and unveil the secrets that soar beyond the skies.

## Objective

Reproduce the documented solution for Woodchecker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, strings

## Phases

### exploitation: Solution

There's a few intended paths to solve this. You can either: 1. Simplify the repeated bits into single instructions (e.g. INC(160)) and discover that there's a lot of repetition. From there, you can generate the entire program in maybe 40 lines of python code, which allows you to notice that the transformation is linear. Specifically, it just repeats xors each bit[i] into bit[i-1] and bit[i-2]. Or, 2. Start with the trail of "LOAD-CDEC"s at the end to infer that you must end up with a trail of 1s

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/re/woodchecker/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/woodchecker/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
