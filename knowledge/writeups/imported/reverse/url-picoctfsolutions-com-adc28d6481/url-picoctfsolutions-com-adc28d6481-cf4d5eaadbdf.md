# vault-door-training picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F16EE83F468E566E`
> Repository: url/picoctfsolutions-com-adc28d6481
> Original path: https://picoctfsolutions.com/picoctf-2019-vault-door-training
> Source: https://picoctfsolutions.com/picoctf-2019-vault-door-training
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

Our security team wrote a vault to protect our password. Can you defeat it? The Java source code is provided. Setup Download VaultDoorTraining.java from the challenge page.

## Concept

Our security team wrote a vault to protect our password. Can you defeat it? The Java source code is provided. Setup Download VaultDoorTraining.java from the challenge page.

## Objective

Reproduce the documented solution for vault-door-training picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

gdb, strings, file, ghidra, git, frida

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Read the checkPassword methodObservationThe challenge hands you the Java source directly, so there is nothing to reverse. The method name checkPassword() says exactly where the comparison lives, and the expected password will be sitting there as a plain string.Open VaultDoorTraining.java and locate the checkPassword() method. The password is hardcoded as a plain string literal - no encryption, no obf

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-adc28d6481`
- Path: `https://picoctfsolutions.com/picoctf-2019-vault-door-training`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-vault-door-training

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
