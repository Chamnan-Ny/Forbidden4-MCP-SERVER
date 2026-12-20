# Marinated Salad

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67CB5BE994A751CB`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/Marinated_Salad.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Marinated_Salad.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

Excuse me waiter, P Dvbsk sprl h Jhlzhy Zhshk dpao <REDACTED_FLAG>

## Concept

Excuse me waiter, P Dvbsk sprl h Jhlzhy Zhshk dpao <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Marinated Salad and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

cyberchef

## Phases

### exploitation: Solution

If we run "P Dvbsk sprl h Jhlzhy Zhshk dpao <REDACTED_FLAG>" through ROT-19, we get: This means that the two part of the sentence are encrypted with different ciphers. ROT ciphers are often called "Caesar cipher". From Wikipedia: The encryption step performed by a Caesar cipher is often incorporated as part of more complex schemes, such as the Vigenère cipher, and still has modern application in the ROT13 system. Caesar salad are often served with vinaigrette

```bash
root@kali:/media/sf_CTFs/technion/Marinated_Salad# export NODE_PATH=$(npm root --quiet -g)
root@kali:/media/sf_CTFs/technion/Marinated_Salad# node
const chef = require("cyberchef");
undefined
chef.ROT13("P Dvbsk sprl h Jhlzhy Zhshk dpao <REDACTED_FLAG>", [true, true, 19])
I Would like a Caesar Salad with <REDACTED_FLAG>
```

### exploitation: Solution (command 2)

If we run "P Dvbsk sprl h Jhlzhy Zhshk dpao <REDACTED_FLAG>" through ROT-19, we get: This means that the two part of the sentence are encrypted with different ciphers. ROT ciphers are often called "Caesar cipher". From Wikipedia: The encryption step performed by a Caesar cipher is often incorporated as part of more complex schemes, such as the Vigenère cipher, and still has modern application in the ROT13 system. Caesar salad are often served with vinaigrette

```bash
chef.vigenèreDecode("<REDACTED_FLAG>", ["flag"])
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/Marinated_Salad.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Marinated_Salad.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
