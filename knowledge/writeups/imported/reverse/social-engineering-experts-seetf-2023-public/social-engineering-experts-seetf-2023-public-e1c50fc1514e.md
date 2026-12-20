# Linear Programming

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC8B74DE73FDC79A`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/re/linear-programming/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/linear-programming/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

We've intercepted a message from the future! Unfortunately the message is protected by a password, and the software checks the password by running a GINORMOUS linear program. I guess the future just has more powerful computers, but we'd have to settle for waiting a few seconds for the result. Our team has extracted out the password checking code into a nice python script, can you recover the password? Note: Access to a fast MILP solver isn't needed to solve this challenge.

## Concept

We've intercepted a message from the future! Unfortunately the message is protected by a password, and the software checks the password by running a GINORMOUS linear program. I guess the future just has more powerful computers, but we'd have to settle for waiting a few seconds for the result. Our team has extracted out the password checking code into a nice python script, can you recover the password? Note: Access to a fast MILP solver isn't needed to solve this challenge.

## Objective

Reproduce the documented solution for Linear Programming and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

This is possibly the most difficult challenge I've written, and I can't make it easier because of how stupidly fast modern MILP solvers are. Read solve/solve.ipynb TLDR: 1. Figure out how to relate each variable to the input. Should result in a graph (like an AST) of operations 2. Reverse each operation. There are only two. One of them is XOR the other one is whatever, just treat it like an SBOX. 3. Figure out which variables are the "terminal", i.e., no matter the input, these variables _must_

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/re/linear-programming/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/linear-programming/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
