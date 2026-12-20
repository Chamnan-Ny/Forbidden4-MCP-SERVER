# function overwrite picoCTF 2022 Solution - picoctf 2022 function overwrite

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1943CA91FA2A2F0B`
> Repository: url/picoctfsolutions-com-469680ccd5
> Original path: https://picoctfsolutions.com/picoctf-2022-function-overwrite
> Source: https://picoctfsolutions.com/picoctf-2022-function-overwrite
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The C source is provided. The program reads a 'story', scores it by summing the ASCII values of its characters, then calls a function pointer (check) that initially points at hard_checker. hard_checker demands an impossible score (13371337), but easy_checker only needs 1337. The bug: you can add a value to fun[num1] with a signed, unbounded index, so the index that lands on the check pointer lets you redirect it to easy_checker.

## Concept

The C source is provided. The program reads a 'story', scores it by summing the ASCII values of its characters, then calls a function pointer (check) that initially points at hard_checker. hard_checker demands an impossible score (13371337), but easy_checker only needs 1337. The bug: you can add a value to fun[num1] with a signed, unbounded index, so the index that lands on the check pointer lets you redirect it to easy_checker.

## Objective

Apply the documented picoctf 2022 function overwrite technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The C source is provided. The program reads a 'story', scores it by summing the ASCII values of its characters, then calls a function pointer (check) that initially points at hard_
- picoctf 2022 function overwrite

## Tools

objdump, file

## Phases

### analysis: Recognize picoctf 2022 function overwrite

The C source is provided. The program reads a 'story', scores it by summing the ASCII values of its characters, then calls a function pointer (check) that initially points at hard_checker. hard_checker demands an impossible score (13371337), but easy_checker only needs 1337. The bug: you can add a value to fun[num1] with a signed, unbounded index, so the index that lands on the check pointer lets you redirect it to easy_checker.

### exploitation: picoctf 2022 function overwrite

Apply the documented picoctf 2022 function overwrite technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 vuln

### analysis: picoctf 2022 function overwrite (implementation 2)

Apply the documented picoctf 2022 function overwrite technique with challenge-specific parameters and inspect the result.

**Expected:** file
 vuln
   # 32-bit ELF -> 4-byte pointers

### analysis: picoctf 2022 function overwrite (implementation 3)

Apply the documented picoctf 2022 function overwrite technique with challenge-specific parameters and inspect the result.

```bash
objdump
 -t
 vuln
 |
 grep
 -E
 'fun|check|hard_checker|easy_checker'
```

## Source

- Repository: `url/picoctfsolutions-com-469680ccd5`
- Path: `https://picoctfsolutions.com/picoctf-2022-function-overwrite`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-function-overwrite

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
