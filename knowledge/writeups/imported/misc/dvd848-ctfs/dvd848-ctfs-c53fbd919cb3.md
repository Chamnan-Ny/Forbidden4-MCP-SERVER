# Databases

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-864C36B1C62716AB`
> Repository: Dvd848/CTFs
> Original path: 2021_Technion_DDD/Databases.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion_DDD/Databases.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `ai_prompt_injection`
**Platform:** 2021 Technion DDD
**Difficulty:** 

## Description

I took Database Systems last semester and found this message on the back of the exam, I don't think it has something to do with the course...

## Concept

I took Database Systems last semester and found this message on the back of the exam, I don't think it has something to do with the course...

## Objective

Reproduce the documented solution for Databases and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

cyberchef

## Phases

### exploitation: Solution

It's clear that this is binary, what does it mean? That looks like Hex: That looks like Base32: That looks like base64, just reversed: That looks like base85:

```javascript
> const chef = require("/home/user/utils/CyberChef/");
undefined
> const phase1 = fs.readFileSync("databases.txt")
undefined
> phase2 = chef.fromBinary(phase1)
48 55 34 46 47 55 33 4c 4a 46 55 55 34 4f 43 42 4b 56 4b 47 45 4d 4b 57 4d 51 59 57 57 4d 43 52 47 34 32 45 4b 54 4a 52 4e 42 57 45 59 54 43 47 4b 52 48 48 43 53 53 48 4b 34 58 55 53 56 43 4f 4a 46 46 46 49 55 4c 4c 4d 52 34 55 36 55 4b 4b 4e 4e 47 56 49 34 44 4a 4b 35 45 57 49 56 33 43 4e 34 34 46 4f 55 49 3d
```

### exploitation: Solution (command 2)

It's clear that this is binary, what does it mean? That looks like Hex: That looks like Base32: That looks like base64, just reversed: That looks like base85:

```javascript
> phase3 = chef.fromHex(phase2)
HU4FGU3LJFUU4OCBKVKGEMKWMQYWWMCRG42EKTJRNBWEYTCGKRHHCSSHK4XUSVCOJFFFIULLMR4U6UKKNNGVI4DJK5EWIV3CN44FOUI=
```

### exploitation: Solution (command 3)

It's clear that this is binary, what does it mean? That looks like Hex: That looks like Base32: That looks like base64, just reversed: That looks like base85:

```javascript
> phase4 = chef.fromBase32(phase3)
=8SSkIiN8AUTb1Vd1k0Q74EM1hlLLFTNqJGW/ITNIJTQkdyOQJkMTpiWIdWbo8WQ
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Technion_DDD/Databases.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion_DDD/Databases.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
