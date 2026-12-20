# stack cache picoCTF 2022 Solution - picoctf 2022 stack cache

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C66ED34164BA7660`
> Repository: url/picoctfsolutions-com-8b36d66b39
> Original path: https://picoctfsolutions.com/picoctf-2022-stack-cache
> Source: https://picoctfsolutions.com/picoctf-2022-stack-cache
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The name is the hint: the flag gets cached on the stack and never cleaned up. There is no format string and no ret2libc here. A buffer overflow lets you redirect execution so that win() loads the flag into a stack buffer (but never prints it), then UnderConstruction() prints uninitialized stack slots that still hold those leftover flag bytes.

## Concept

The name is the hint: the flag gets cached on the stack and never cleaned up. There is no format string and no ret2libc here. A buffer overflow lets you redirect execution so that win() loads the flag into a stack buffer (but never prints it), then UnderConstruction() prints uninitialized stack slots that still hold those leftover flag bytes.

## Objective

Apply the documented picoctf 2022 stack cache technique when a challenge shows the same pattern.

## Prerequisites

- Cyclic Pattern GeneratorGenerate de Bruijn cyclic patterns and find buffer overflow offsets. The browser equivalent of pwntools cyclic and cyclic_find. pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The name is the hint: the flag gets cached on the stack and never cleaned up. There is no format string and no ret2libc here. A buffer overflow lets you redirect execution so that
- picoctf 2022 stack cache

## Tools

wget, netcat, objdump, file, ghidra

## Phases

### analysis: Recognize picoctf 2022 stack cache

The name is the hint: the flag gets cached on the stack and never cleaned up. There is no format string and no ret2libc here. A buffer overflow lets you redirect execution so that win() loads the flag into a stack buffer (but never prints it), then UnderConstruction() prints uninitialized stack slots that still hold those leftover flag bytes.

### exploitation: picoctf 2022 stack cache

Apply the documented picoctf 2022 stack cache technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://artifacts.picoctf.net/c/121/vuln
```

### analysis: picoctf 2022 stack cache (implementation 2)

Apply the documented picoctf 2022 stack cache technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 vuln

### analysis: picoctf 2022 stack cache (implementation 3)

Apply the documented picoctf 2022 stack cache technique with challenge-specific parameters and inspect the result.

**Expected:** file
 vuln
    # ELF 32-bit LSB executable, Intel i386, statically linked, not stripped

## Source

- Repository: `url/picoctfsolutions-com-8b36d66b39`
- Path: `https://picoctfsolutions.com/picoctf-2022-stack-cache`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2022-stack-cache

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
