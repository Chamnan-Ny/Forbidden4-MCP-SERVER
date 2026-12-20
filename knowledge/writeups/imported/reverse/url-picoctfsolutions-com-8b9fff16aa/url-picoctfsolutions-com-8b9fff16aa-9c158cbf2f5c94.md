# zero to hero picoCTF 2019 Solution - picoctf 2019 zero to hero

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05596FE86A490DF5`
> Repository: url/picoctfsolutions-com-8b9fff16aa
> Original path: https://picoctfsolutions.com/picoctf-2019-zero-to-hero
> Source: https://picoctfsolutions.com/picoctf-2019-zero-to-hero
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A heap menu challenge running on libc 2.29. You can add and remove power-up strings. The binary hands you a libc address at startup and contains a hidden win function. Exploit the heap to get code execution.

## Concept

A heap menu challenge running on libc 2.29. You can add and remove power-up strings. The binary hands you a libc address at startup and contains a hidden win function. Exploit the heap to get code execution.

## Objective

Apply the documented picoctf 2019 zero to hero technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A heap menu challenge running on libc 2.29. You can add and remove power-up strings. The binary hands you a libc address at startup and contains a hidden win function. Exploit the
- picoctf 2019 zero to hero

## Tools

wget, netcat, strings

## Phases

### analysis: Recognize picoctf 2019 zero to hero

A heap menu challenge running on libc 2.29. You can add and remove power-up strings. The binary hands you a libc address at startup and contains a hidden win function. Exploit the heap to get code execution.

### exploitation: picoctf 2019 zero to hero

Apply the documented picoctf 2019 zero to hero technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/zero_to_hero
```

### analysis: picoctf 2019 zero to hero (implementation 2)

Apply the documented picoctf 2019 zero to hero technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 zero_to_hero

### analysis: picoctf 2019 zero to hero (implementation 3)

Apply the documented picoctf 2019 zero to hero technique with challenge-specific parameters and inspect the result.

```bash
nc
```

## Source

- Repository: `url/picoctfsolutions-com-8b9fff16aa`
- Path: `https://picoctfsolutions.com/picoctf-2019-zero-to-hero`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2019-zero-to-hero

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
