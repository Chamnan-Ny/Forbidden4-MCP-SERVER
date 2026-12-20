# offset-cycleV2 picoCTF 2026 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FB2E53BFFD0DE695`
> Repository: url/picoctfsolutions-com-a7adddf803
> Original path: https://picoctfsolutions.com/picoctf-2026-offset-cyclev2
> Source: https://picoctfsolutions.com/picoctf-2026-offset-cyclev2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** picoCTF
**Difficulty:** 

## Description

It's a race against time. Solve the binary exploit ASAP. Setup Launch the challenge instance and connect via netcat. Like offset-cycle but with an additional mitigation or constraint.

## Concept

It's a race against time. Solve the binary exploit ASAP. Setup Launch the challenge instance and connect via netcat. Like offset-cycle but with an additional mitigation or constraint.

## Objective

Reproduce the documented solution for offset-cycleV2 picoCTF 2026 Solution and recover the flag.

## Prerequisites

- Cyclic Pattern GeneratorGenerate de Bruijn cyclic patterns and find buffer overflow offsets. The browser equivalent of pwntools cyclic and cyclic_find. pwntools Payload BuilderPack integers into little-endian bytes (p32 / p64), unpack bytes back to integers, and build flat ROP payloads with offset-based insertion.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python, pwntools, gdb, checksec, objdump, strings, file

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. 1. Step 1Check protections - NX is disabledObservationThis is offset-cycle with something changed. Run checksec first and see exactly what, before picking a technique.Run checksec on the binary. Unlike offset-cycle which used ret2win, this version has NX disabled, meaning the stack is executable. The intended technique is a jmp rsp gadget + shellcode injected on the stack.bashchecksec --file=./vulnbash# Expec

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-a7adddf803`
- Path: `https://picoctfsolutions.com/picoctf-2026-offset-cyclev2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2026-offset-cyclev2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
