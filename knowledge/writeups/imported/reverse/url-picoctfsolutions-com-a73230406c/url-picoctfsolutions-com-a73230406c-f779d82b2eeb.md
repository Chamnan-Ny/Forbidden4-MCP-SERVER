# vault-door-1 picoCTF 2019 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-941A7167C9E8E418`
> Repository: url/picoctfsolutions-com-a73230406c
> Original path: https://picoctfsolutions.com/picoctf-2019-vault-door-1
> Source: https://picoctfsolutions.com/picoctf-2019-vault-door-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** 

## Description

This vault uses some complicated arrays to store the password. Can you decrypt it? The Java source code is provided. Setup Download VaultDoor1.java from the challenge page.

## Concept

This vault uses some complicated arrays to store the password. Can you decrypt it? The Java source code is provided. Setup Download VaultDoor1.java from the challenge page.

## Objective

Reproduce the documented solution for vault-door-1 picoCTF 2019 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, gdb, strings, file, ghidra, radare2, jadx, frida

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Trace the character index checksObservationcheckPassword() in VaultDoor1.java is a long chain of charAt(i) == 'x' comparisons. Every required character and its exact position is spelled out in the source, so the password can be extracted without running anything.Open VaultDoor1.java and inspect checkPassword(). The method checks individual characters at specific indices using charAt() - for example,

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-a73230406c`
- Path: `https://picoctfsolutions.com/picoctf-2019-vault-door-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-vault-door-1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
