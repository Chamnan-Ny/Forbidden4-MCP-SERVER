# x-sixty-what picoCTF 2022 Solution - picoctf 2022 x sixty what

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73A7D29A418CBADA`
> Repository: url/picoctfsolutions-com-e2de72f6d6
> Original path: https://picoctfsolutions.com/picoctf-2022-x-sixty-what
> Source: https://picoctfsolutions.com/picoctf-2022-x-sixty-what
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A 64-bit buffer overflow with no stack canary. Overflow the stack buffer to control RIP (the 64-bit instruction pointer) and redirect execution to a flag-printing function.

## Concept

A 64-bit buffer overflow with no stack canary. Overflow the stack buffer to control RIP (the 64-bit instruction pointer) and redirect execution to a flag-printing function.

## Objective

Apply the documented picoctf 2022 x sixty what technique when a challenge shows the same pattern.

## Prerequisites

- Cyclic Pattern GeneratorGenerate de Bruijn cyclic patterns and find buffer overflow offsets. The browser equivalent of pwntools cyclic and cyclic_find. pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A 64-bit buffer overflow with no stack canary. Overflow the stack buffer to control RIP (the 64-bit instruction pointer) and redirect execution to a flag-printing function.
- picoctf 2022 x sixty what

## Tools

pwntools, checksec, objdump, file

## Phases

### analysis: Recognize picoctf 2022 x sixty what

A 64-bit buffer overflow with no stack canary. Overflow the stack buffer to control RIP (the 64-bit instruction pointer) and redirect execution to a flag-printing function.

### exploitation: picoctf 2022 x sixty what

Apply the documented picoctf 2022 x sixty what technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 vuln

### analysis: picoctf 2022 x sixty what (implementation 2)

Apply the documented picoctf 2022 x sixty what technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=vuln

### analysis: picoctf 2022 x sixty what (implementation 3)

Apply the documented picoctf 2022 x sixty what technique with challenge-specific parameters and inspect the result.

```bash
objdump
 -d
 vuln
 |
 grep
 ''
```

## Source

- Repository: `url/picoctfsolutions-com-e2de72f6d6`
- Path: `https://picoctfsolutions.com/picoctf-2022-x-sixty-what`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-x-sixty-what

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
