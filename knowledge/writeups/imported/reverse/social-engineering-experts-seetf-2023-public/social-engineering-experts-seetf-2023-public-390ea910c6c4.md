# NOW

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B231249DDF2D6D3B`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/re/NOW/README.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/NOW/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

1. One can find 3 long hexstrings by running strings on the ELF. 2. After some reversing one should find 2 functions being called in main. 3. The first is flip(), which on a hexstring d, flips every '1' in d's binary to a '0' and every '0' to a '1' 4. The second is power(), which used on two hexstrings c and d, computes pow(c,d,n) with n as the third hexstring in the binary, which stores the output in c 5. The flag is the result of c after power() is called.

## Concept

1. One can find 3 long hexstrings by running strings on the ELF. 2. After some reversing one should find 2 functions being called in main. 3. The first is flip(), which on a hexstring d, flips every '1' in d's binary to a '0' and every '0' to a '1' 4. The second is power(), which used on two hexstrings c and d, computes pow(c,d,n) with n as the third hexstring in the binary, which stores the output in c 5. The flag is the result of c after power() is called.

## Objective

Reproduce the documented solution for NOW and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

strings

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Aaaa why does this binary take so long?! I want the flag NOW, N. O. W. NOW!!!!!

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Give participants the ELF binary in dist folder/

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/re/NOW/README.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/re/NOW/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
