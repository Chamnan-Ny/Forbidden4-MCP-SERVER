# ARMssembly 0 picoCTF 2021 Solution - picoctf 2021 armssembly 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4AE8DF0D9D380A88`
> Repository: url/picoctfsolutions-com-59ac2ad587
> Original path: https://picoctfsolutions.com/picoctf-2021-armssembly-0
> Source: https://picoctfsolutions.com/picoctf-2021-armssembly-0
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

What integer does this ARM assembly program return when given arguments 182476535 and 3742084308? Flag format: <REDACTED_FLAG> - 8 lowercase hex characters representing a 32-bit value.

## Concept

What integer does this ARM assembly program return when given arguments 182476535 and 3742084308? Flag format: <REDACTED_FLAG> - 8 lowercase hex characters representing a 32-bit value.

## Objective

Apply the documented picoctf 2021 armssembly 0 technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- What integer does this ARM assembly program return when given arguments 182476535 and 3742084308? Flag format: <REDACTED_FLAG> - 8 lowercase hex characters representing a 32-bit va
- picoctf 2021 armssembly 0
- For what argument does this ARM program print 'win'? Flag format: <REDACTED_FLAG> - 8 lowercase hex characters representing the argument as a 32-bit value.
- picoctf 2021 armssembly 1
- What integer does this ARM program print with argument 2403814618? Flag format: <REDACTED_FLAG> - 8 lowercase hex characters.
- picoctf 2021 armssembly 2

## Tools

wget

## Phases

### analysis: Recognize picoctf 2021 armssembly 0

What integer does this ARM assembly program return when given arguments 182476535 and 3742084308? Flag format: <REDACTED_FLAG> - 8 lowercase hex characters representing a 32-bit value.

### exploitation: picoctf 2021 armssembly 0

Apply the documented picoctf 2021 armssembly 0 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/chall.S
```

### analysis: Recognize picoctf 2021 armssembly 1

For what argument does this ARM program print 'win'? Flag format: <REDACTED_FLAG> - 8 lowercase hex characters representing the argument as a 32-bit value.

### exploitation: picoctf 2021 armssembly 1

Apply the documented picoctf 2021 armssembly 1 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/chall_1.S
```

### analysis: Recognize picoctf 2021 armssembly 2

What integer does this ARM program print with argument 2403814618? Flag format: <REDACTED_FLAG> - 8 lowercase hex characters.

### exploitation: picoctf 2021 armssembly 2

Apply the documented picoctf 2021 armssembly 2 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/chall_2.S
```

## Source

- Repository: `url/picoctfsolutions-com-59ac2ad587`
- Path: `https://picoctfsolutions.com/picoctf-2021-armssembly-0`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-armssembly-0
- Source: https://picoctfsolutions.com/picoctf-2021-armssembly-1
- Source: https://picoctfsolutions.com/picoctf-2021-armssembly-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
