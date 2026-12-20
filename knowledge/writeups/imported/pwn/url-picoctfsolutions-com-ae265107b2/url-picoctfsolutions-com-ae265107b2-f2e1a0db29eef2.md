# Binary Gauntlet 2 picoCTF 2021 Solution - picoctf 2021 binary gauntlet 2

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-791B0A293EC8F6B0`
> Repository: url/picoctfsolutions-com-ae265107b2
> Original path: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-2
> Source: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Level 3 of Binary Gauntlet. NX is disabled so the stack is executable, but ASLR is on, which means the stack moves every run. Use the format string vulnerability to leak a stack address, compute where your buffer landed, then overflow the return address to jump straight to your shellcode.

## Concept

Level 3 of Binary Gauntlet. NX is disabled so the stack is executable, but ASLR is on, which means the stack moves every run. Use the format string vulnerability to leak a stack address, compute where your buffer landed, then overflow the return address to jump straight to your shellcode.

## Objective

Apply the documented picoctf 2021 binary gauntlet 2 technique when a challenge shows the same pattern.

## Prerequisites

- Cyclic Pattern GeneratorGenerate de Bruijn cyclic patterns and find buffer overflow offsets. The browser equivalent of pwntools cyclic and cyclic_find. pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Level 3 of Binary Gauntlet. NX is disabled so the stack is executable, but ASLR is on, which means the stack moves every run. Use the format string vulnerability to leak a stack ad
- picoctf 2021 binary gauntlet 2

## Tools

wget, checksec, file

## Phases

### analysis: Recognize picoctf 2021 binary gauntlet 2

Level 3 of Binary Gauntlet. NX is disabled so the stack is executable, but ASLR is on, which means the stack moves every run. Use the format string vulnerability to leak a stack address, compute where your buffer landed, then overflow the return address to jump straight to your shellcode.

### exploitation: picoctf 2021 binary gauntlet 2

Apply the documented picoctf 2021 binary gauntlet 2 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/vuln
```

### analysis: picoctf 2021 binary gauntlet 2 (implementation 2)

Apply the documented picoctf 2021 binary gauntlet 2 technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 vuln

### analysis: picoctf 2021 binary gauntlet 2 (implementation 3)

Apply the documented picoctf 2021 binary gauntlet 2 technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=./vuln

## Source

- Repository: `url/picoctfsolutions-com-ae265107b2`
- Path: `https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
