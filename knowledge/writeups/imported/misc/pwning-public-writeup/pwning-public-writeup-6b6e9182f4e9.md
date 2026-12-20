# Swap Returns — Pwnable Challenge — Writeup by Corwin de Boor (@strikeskids)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-45F85E407C7B3A0C`
> Repository: pwning/public-writeup
> Original path: twctf2018/swap_returns/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/swap_returns/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

In a choice-action style problem, you can set up two addresses or swap the memory values between addresses you've set up.

## Concept

In a choice-action style problem, you can set up two addresses or swap the memory values between addresses you've set up.

## Objective

Reproduce the documented solution for Swap Returns — Pwnable Challenge — Writeup by Corwin de Boor (@strikeskids) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Phases

### exploitation: Solution

First, we need to get a leak. Swapping atoi and printf in the .got allows us to print out a stack address by sending %p as the number. We can't just do a printf exploit because we only have 2 characters (smart thinking). By setting the second address to the location of the first address in memory, we are able to write an arbitrary character into .bss. Namely addr1 = &bss[ch]; addr2 = &addr1; writes ch into bss + ch. We grab the libc address of printf from the .got, overwrite the low three bytes

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/swap_returns/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/swap_returns/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
