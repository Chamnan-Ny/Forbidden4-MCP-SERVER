# Binary Gauntlet 1 picoCTF 2021 Solution - picoctf 2021 binary gauntlet 1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BC18D2ED1F9520EC`
> Repository: url/picoctfsolutions-com-8b1ab6f2df
> Original path: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-1
> Source: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-1
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Level 2 of Binary Gauntlet. The program has no stack canary, no PIE, and - crucially - NX is disabled, so the stack is executable. It also prints the address of the destination buffer before reading input, handing you the exact address you need to redirect execution to shellcode.

## Concept

Level 2 of Binary Gauntlet. The program has no stack canary, no PIE, and - crucially - NX is disabled, so the stack is executable. It also prints the address of the destination buffer before reading input, handing you the exact address you need to redirect execution to shellcode.

## Objective

Apply the documented picoctf 2021 binary gauntlet 1 technique when a challenge shows the same pattern.

## Prerequisites

- Cyclic Pattern GeneratorGenerate de Bruijn cyclic patterns and find buffer overflow offsets. The browser equivalent of pwntools cyclic and cyclic_find. pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Level 2 of Binary Gauntlet. The program has no stack canary, no PIE, and - crucially - NX is disabled, so the stack is executable. It also prints the address of the destination buf
- picoctf 2021 binary gauntlet 1

## Tools

wget, checksec, file

## Phases

### analysis: Recognize picoctf 2021 binary gauntlet 1

Level 2 of Binary Gauntlet. The program has no stack canary, no PIE, and - crucially - NX is disabled, so the stack is executable. It also prints the address of the destination buffer before reading input, handing you the exact address you need to redirect execution to shellcode.

### exploitation: picoctf 2021 binary gauntlet 1

Apply the documented picoctf 2021 binary gauntlet 1 technique with challenge-specific parameters and inspect the result.

```bash
wget
 
/vuln
```

### analysis: picoctf 2021 binary gauntlet 1 (implementation 2)

Apply the documented picoctf 2021 binary gauntlet 1 technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 vuln

### analysis: picoctf 2021 binary gauntlet 1 (implementation 3)

Apply the documented picoctf 2021 binary gauntlet 1 technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=vuln

## Source

- Repository: `url/picoctfsolutions-com-8b1ab6f2df`
- Path: `https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-1`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-1

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
