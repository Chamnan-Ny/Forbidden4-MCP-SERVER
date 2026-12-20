# two-sum picoCTF 2023 Solution - picoctf 2023 two sum

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F79FF438C367815`
> Repository: url/picoctfsolutions-com-0114d9ed9a
> Original path: https://picoctfsolutions.com/picoctf-2023-two-sum
> Source: https://picoctfsolutions.com/picoctf-2023-two-sum
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The bank's challenge asks for two positive integers that satisfy n1 > n1 + n2 or n2 > n1 + n2. Triggering 32-bit integer overflow is the intended exploit.

## Concept

The bank's challenge asks for two positive integers that satisfy n1 > n1 + n2 or n2 > n1 + n2. Triggering 32-bit integer overflow is the intended exploit.

## Objective

Apply the documented picoctf 2023 two sum technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The bank's challenge asks for two positive integers that satisfy n1 > n1 + n2 or n2 > n1 + n2. Triggering 32-bit integer overflow is the intended exploit.
- picoctf 2023 two sum

## Tools

wget, netcat

## Phases

### analysis: Recognize picoctf 2023 two sum

The bank's challenge asks for two positive integers that satisfy n1 > n1 + n2 or n2 > n1 + n2. Triggering 32-bit integer overflow is the intended exploit.

### exploitation: picoctf 2023 two sum

Apply the documented picoctf 2023 two sum technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/456/flag.c
```

### analysis: picoctf 2023 two sum (implementation 2)

Apply the documented picoctf 2023 two sum technique with challenge-specific parameters and inspect the result.

**Expected:** printf
 '2147483647\n2147483647\n'
 |
 nc
 saturn.picoctf.net

## Source

- Repository: `url/picoctfsolutions-com-0114d9ed9a`
- Path: `https://picoctfsolutions.com/picoctf-2023-two-sum`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2023-two-sum

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
