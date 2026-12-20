# Brainary

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-56F1556DB1633756`
> Repository: Dvd848/CTFs
> Original path: 2020_Technion/Brainary.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Brainary.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2020 Technion
**Difficulty:** 

## Description

It stares at the endless abyss of darkness. The abyss reflects. Knowing it can never see light again, it seeks the truth. The universe reveals its mysteries through endless streams of numericals. Burned with the passion to learn, the raven child seeks new ways to reach out. A text file was attached.

## Concept

It stares at the endless abyss of darkness. The abyss reflects. Knowing it can never see light again, it seeks the truth. The universe reveals its mysteries through endless streams of numericals. Burned with the passion to learn, the raven child seeks new ways to reach out. A text file was attached.

## Objective

Reproduce the documented solution for Brainary and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file, cyberchef

## Phases

### exploitation: Solution

Let's check the attached file: Looks like braille. It can be decoded with CyberChef: Let's decode as Braille: Now it looks like binary: Now it looks like Base64:

```bash
root@kali:/media/sf_CTFs/technion/Brainary# export NODE_PATH=$(npm root --quiet -g)
root@kali:/media/sf_CTFs/technion/Brainary# node
const chef = require("cyberchef");
undefined
const fs = require('fs');
const b = fs.readFileSync('brainary.txt', 'utf8');
```

**Expected:** root@kali:/media/sf_CTFs/technion/Brainary# cat brainary.txt
⠴⠂⠴⠂⠂⠴⠴⠂⠀⠴⠴⠂⠂⠴⠴⠂⠂⠀⠴⠂⠴⠴⠂⠂⠂⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠴⠂⠂⠂⠀⠴⠂⠴⠴⠂⠂⠂⠴⠀⠴⠂⠂⠴⠂⠂⠂⠂⠀⠴⠂⠂⠴⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠂⠴⠂⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠂⠂⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠂⠂⠴⠀⠴⠂⠂⠂⠴⠂⠴⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠴⠂⠀⠴⠂⠴⠴⠴⠂⠂⠂⠀⠴⠂⠴⠂⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠂⠴⠴⠀⠴⠂⠴⠴⠴⠂⠂⠂⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠂⠴⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠂⠂⠀⠴⠂⠂⠴⠂⠂⠴⠂⠀⠴⠂⠴⠂⠴⠴⠂⠴⠀⠴⠂⠂⠴⠴⠂⠂⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠂⠴⠴⠴⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠴⠂⠂⠴⠴⠴⠀⠴⠴⠂⠂⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠂⠂⠀⠴⠴⠂⠂⠴⠴⠴⠂⠀⠴⠴⠂⠂⠂⠴⠴⠂⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠴⠂⠴⠴⠀⠴⠴⠂⠂⠴⠴⠂⠴⠀⠴⠂⠴⠴⠴⠂⠂⠴⠀⠴⠂⠂⠂⠴⠴⠂⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠴⠂⠂⠂⠀⠴⠴⠂⠂⠴⠂⠴⠂⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠴⠂⠴⠴⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠴⠂⠂⠂⠂⠴⠂

### exploitation: Solution (command 2)

Let's check the attached file: Looks like braille. It can be decoded with CyberChef: Let's decode as Braille: Now it looks like binary: Now it looks like Base64:

```javascript
> chef.fromBraille(b)
01011001 00110011 01001110 00110000 01011010 01010111 01001110 01101111 01100010 01101101 01101100 01110110 01100010 01101110 01110100 00110000 01100001 01000111 01010110 01100110 01100100 01000111 01101000 01110000 01100011 01101101 01010010 01100110 01011010 01011000 01101100 01101100 01011000 00110010 01101000 01101000 01100011 00110001 00111001 01101000 01100100 00110010 01000110 01110010 01011010 01010111 00110101 01101100 01011010 01001000 00110000 00111101
```

**Expected:** root@kali:/media/sf_CTFs/technion/Brainary# cat brainary.txt
⠴⠂⠴⠂⠂⠴⠴⠂⠀⠴⠴⠂⠂⠴⠴⠂⠂⠀⠴⠂⠴⠴⠂⠂⠂⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠴⠂⠂⠂⠀⠴⠂⠴⠴⠂⠂⠂⠴⠀⠴⠂⠂⠴⠂⠂⠂⠂⠀⠴⠂⠂⠴⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠂⠴⠂⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠂⠂⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠂⠂⠴⠀⠴⠂⠂⠂⠴⠂⠴⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠴⠂⠀⠴⠂⠴⠴⠴⠂⠂⠂⠀⠴⠂⠴⠂⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠂⠴⠴⠀⠴⠂⠴⠴⠴⠂⠂⠂⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠂⠴⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠂⠂⠀⠴⠂⠂⠴⠂⠂⠴⠂⠀⠴⠂⠴⠂⠴⠴⠂⠴⠀⠴⠂⠂⠴⠴⠂⠂⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠂⠴⠴⠴⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠴⠂⠂⠴⠴⠴⠀⠴⠴⠂⠂⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠂⠂⠀⠴⠴⠂⠂⠴⠴⠴⠂⠀⠴⠴⠂⠂⠂⠴⠴⠂⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠴⠂⠴⠴⠀⠴⠴⠂⠂⠴⠴⠂⠴⠀⠴⠂⠴⠴⠴⠂⠂⠴⠀⠴⠂⠂⠂⠴⠴⠂⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠴⠂⠂⠂⠀⠴⠴⠂⠂⠴⠂⠴⠂⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠴⠂⠴⠴⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠴⠂⠂⠂⠂⠴⠂

### exploitation: Solution (command 3)

Let's check the attached file: Looks like braille. It can be decoded with CyberChef: Let's decode as Braille: Now it looks like binary: Now it looks like Base64:

```javascript
> chef.bake(b, [chef.fromBraille, chef.fromBinary])
Y3N0ZWNobmlvbnt0aGVfdGhpcmRfZXllX2hhc19hd2FrZW5lZH0=
```

**Expected:** root@kali:/media/sf_CTFs/technion/Brainary# cat brainary.txt
⠴⠂⠴⠂⠂⠴⠴⠂⠀⠴⠴⠂⠂⠴⠴⠂⠂⠀⠴⠂⠴⠴⠂⠂⠂⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠴⠂⠂⠂⠀⠴⠂⠴⠴⠂⠂⠂⠴⠀⠴⠂⠂⠴⠂⠂⠂⠂⠀⠴⠂⠂⠴⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠂⠴⠂⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠂⠂⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠂⠂⠴⠀⠴⠂⠂⠂⠴⠂⠴⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠴⠂⠀⠴⠂⠴⠴⠴⠂⠂⠂⠀⠴⠂⠴⠂⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠂⠂⠴⠀⠴⠂⠂⠴⠴⠂⠴⠴⠀⠴⠂⠴⠴⠴⠂⠂⠂⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠂⠴⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠂⠂⠀⠴⠂⠂⠴⠂⠂⠴⠂⠀⠴⠂⠴⠂⠴⠴⠂⠴⠀⠴⠂⠂⠴⠴⠂⠂⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠂⠴⠴⠴⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠴⠂⠂⠴⠴⠴⠀⠴⠴⠂⠂⠴⠴⠂⠴⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠴⠴⠂⠂⠀⠴⠴⠂⠂⠴⠴⠴⠂⠀⠴⠴⠂⠂⠂⠴⠴⠂⠀⠴⠂⠂⠴⠂⠴⠴⠴⠀⠴⠂⠂⠴⠴⠂⠴⠴⠀⠴⠴⠂⠂⠴⠴⠂⠴⠀⠴⠂⠴⠴⠴⠂⠂⠴⠀⠴⠂⠂⠂⠴⠴⠂⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠂⠴⠂⠂⠂⠀⠴⠴⠂⠂⠴⠂⠴⠂⠀⠴⠂⠂⠴⠂⠂⠴⠴⠀⠴⠂⠴⠂⠂⠴⠂⠴⠀⠴⠂⠴⠴⠂⠴⠴⠴⠀⠴⠴⠂⠂⠴⠴⠴⠴⠀⠴⠴⠂⠂⠂⠂⠴⠂

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_Technion/Brainary.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_Technion/Brainary.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
