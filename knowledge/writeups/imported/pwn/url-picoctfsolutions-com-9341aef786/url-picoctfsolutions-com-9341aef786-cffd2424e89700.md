# handoff picoCTF 2025 Solution - picoctf 2025 handoff

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ABA466948417BEB8`
> Repository: url/picoctfsolutions-com-9341aef786
> Original path: https://picoctfsolutions.com/picoctf-2025-handoff
> Source: https://picoctfsolutions.com/picoctf-2025-handoff
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A messaging program stores recipients and their messages on the stack. NX is disabled and PIE is off. Add one recipient and store shellcode in entries[0].msg, then overflow the feedback buffer to redirect execution through a jmp rax gadget, which lands on a stager that pivots rsp into the shellcode stored in entry 0's message buffer.

## Concept

A messaging program stores recipients and their messages on the stack. NX is disabled and PIE is off. Add one recipient and store shellcode in entries[0].msg, then overflow the feedback buffer to redirect execution through a jmp rax gadget, which lands on a stager that pivots rsp into the shellcode stored in entry 0's message buffer.

## Objective

Apply the documented picoctf 2025 handoff technique when a challenge shows the same pattern.

## Prerequisites

- Cyclic Pattern GeneratorGenerate de Bruijn cyclic patterns and find buffer overflow offsets. The browser equivalent of pwntools cyclic and cyclic_find. pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A messaging program stores recipients and their messages on the stack. NX is disabled and PIE is off. Add one recipient and store shellcode in entries[0].msg, then overflow the fee
- picoctf 2025 handoff

## Tools

netcat, checksec, file

## Phases

### analysis: Recognize picoctf 2025 handoff

A messaging program stores recipients and their messages on the stack. NX is disabled and PIE is off. Add one recipient and store shellcode in entries[0].msg, then overflow the feedback buffer to redirect execution through a jmp rax gadget, which lands on a stager that pivots rsp into the shellcode stored in entry 0's message buffer.

### exploitation: picoctf 2025 handoff

Apply the documented picoctf 2025 handoff technique with challenge-specific parameters and inspect the result.

**Expected:** checksec
 --file=handoff

### analysis: picoctf 2025 handoff (implementation 2)

Apply the documented picoctf 2025 handoff technique with challenge-specific parameters and inspect the result.

**Expected:** ROPgadget
 --binary
 handoff
 |
 grep
 'jmp rax'

### analysis: picoctf 2025 handoff (implementation 3)

Apply the documented picoctf 2025 handoff technique with challenge-specific parameters and inspect the result.

```bash
nc
```

## Source

- Repository: `url/picoctfsolutions-com-9341aef786`
- Path: `https://picoctfsolutions.com/picoctf-2025-handoff`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-handoff

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
