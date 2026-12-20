# Binary Gauntlet 3 picoCTF 2021 Solution - picoctf 2021 binary gauntlet 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0967468568D6FF69`
> Repository: url/picoctfsolutions-com-c363f1b969
> Original path: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-3
> Source: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-3
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `ret2libc`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The final stage of the Binary Gauntlet. Unlike Gauntlet 0/1/2, the stack here is non-executable, so the 'leak a stack address and jump to your shellcode' trick from the earlier levels does not work. This level is a ret2libc: leak libc through the format-string bug, then return into a one-gadget.

## Concept

The final stage of the Binary Gauntlet. Unlike Gauntlet 0/1/2, the stack here is non-executable, so the 'leak a stack address and jump to your shellcode' trick from the earlier levels does not work. This level is a ret2libc: leak libc through the format-string bug, then return into a one-gadget.

## Objective

Apply the documented picoctf 2021 binary gauntlet 3 technique when a challenge shows the same pattern.

## Prerequisites

- Cyclic Pattern GeneratorGenerate de Bruijn cyclic patterns and find buffer overflow offsets. The browser equivalent of pwntools cyclic and cyclic_find. pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- The final stage of the Binary Gauntlet. Unlike Gauntlet 0/1/2, the stack here is non-executable, so the 'leak a stack address and jump to your shellcode' trick from the earlier lev
- picoctf 2021 binary gauntlet 3

## Tools

wget, checksec, file

## Phases

### analysis: Recognize picoctf 2021 binary gauntlet 3

The final stage of the Binary Gauntlet. Unlike Gauntlet 0/1/2, the stack here is non-executable, so the 'leak a stack address and jump to your shellcode' trick from the earlier levels does not work. This level is a ret2libc: leak libc through the format-string bug, then return into a one-gadget.

### exploitation: picoctf 2021 binary gauntlet 3

Apply the documented picoctf 2021 binary gauntlet 3 technique with challenge-specific parameters and inspect the result.

```bash
wget
 https://mercury.picoctf.net/static/

/vuln
```

### analysis: picoctf 2021 binary gauntlet 3 (implementation 2)

Apply the documented picoctf 2021 binary gauntlet 3 technique with challenge-specific parameters and inspect the result.

**Expected:** chmod
 +x
 vuln

### analysis: picoctf 2021 binary gauntlet 3 (implementation 3)

Apply the documented picoctf 2021 binary gauntlet 3 technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=vuln

## Source

- Repository: `url/picoctfsolutions-com-c363f1b969`
- Path: `https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-3`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2021-binary-gauntlet-3

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
