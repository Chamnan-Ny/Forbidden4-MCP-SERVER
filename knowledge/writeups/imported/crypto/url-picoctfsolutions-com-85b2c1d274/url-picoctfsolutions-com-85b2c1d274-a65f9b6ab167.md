# vault-door-3 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AB72426A03D31FA0`
> Repository: url/picoctfsolutions-com-85b2c1d274
> Original path: https://picoctfsolutions.com/picoctf-2019-vault-door-3
> Source: https://picoctfsolutions.com/picoctf-2019-vault-door-3
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** picoCTF
**Difficulty:** 

## Description

This vault uses for-loops to scramble the password. Reverse the scramble to find the original. The Java source code is provided. Setup Download VaultDoor3.java from the challenge page.

## Concept

This vault uses for-loops to scramble the password. Reverse the scramble to find the original. The Java source code is provided. Setup Download VaultDoor3.java from the challenge page.

## Objective

Reproduce the documented solution for vault-door-3 picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, gdb, strings, file, ghidra, radare2, frida

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Understand the scrambling loopsObservationcheckPassword() in VaultDoor3.java copies characters into a buffer through several for-loops with different index arithmetic. That is a permutation: the original characters are all still there, just rearranged. Mapping each loop's indices comes first.The checkPassword() method copies characters from the input into a buffer array using index arithmetic from se

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-85b2c1d274`
- Path: `https://picoctfsolutions.com/picoctf-2019-vault-door-3`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-vault-door-3

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
