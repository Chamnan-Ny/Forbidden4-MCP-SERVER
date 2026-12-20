# IntMod

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-20A5849FB4AF9ACF`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: intmod-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/intmod-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The native entry point does not contain a direct flag comparison. Static inspection points toward a VM, but the useful instruction stream is decoded at runtime and is awkward to understand from the stripped binary alone. I used Ghidra to map the native control flow, then traced execution at signal boundaries and recorded the VM instruction buffer as the handler advanced its program counter. The VM uses 16-byte instructions and has 170 instruction slots. The first 90 instructions are reversible operations over five 64-bit registers. The remaining 80 instructions form 40 hash-and-compare pairs. Capturing the decoded stream is the reverse-engineering step; solve.py below contains the recovered

## Concept

The native entry point does not contain a direct flag comparison. Static inspection points toward a VM, but the useful instruction stream is decoded at runtime and is awkward to understand from the stripped binary alone. I used Ghidra to map the native control flow, then traced execution at signal boundaries and recorded the VM instruction buffer as the handler advanced its program counter. The VM uses 16-byte instructions and has 170 instruction slots. The first 90 instructions are reversible operations over five 64-bit registers. The remaining 80 instructions form 40 hash-and-compare pairs. Capturing the decoded stream is the reverse-engineering step; solve.py below contains the recovered

## Objective

Reproduce the documented solution for IntMod and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Turn the checks into equations
- Reproducing the result
- Result

## Tools

python, ghidra

## Phases

### analysis: 2. Turn the checks into equations

Each hash consumes the 40 bytes of the five-register state in reverse order. For a hash with multiplier s and offset c, its accumulator is: The next VM instruction compares output with a constant e. Therefore: There are 40 unknown bytes and 40 independent equations over the prime field $\mathbb{F}_{65521}$. I built the corresponding 40×40 matrix and solved it with Gaussian elimination. The solution consists entirely of byte values, giving the state immediately before the final checks:

**Expected:** h = 0
for b in reversed(state_bytes):
    h = (h * (s mod 65521) + b) mod 65521
output = (h - c) mod 65521
...
sum(state_bytes[j] * (s mod 65521)^j for j in 0..39)
    = (e + c) mod 65521
...
6cafc8323d654776a8dd07eb9952338b9195bea30295dd826fa3c4066f926ed6f2df257bbf94a177

### analysis: Reproducing the result

Requires Python 3.8 or later. The solver is self-contained and uses only the Python standard library: It solves the modular system, reverses the VM prefix, and checks both transformations before printing the recovered block and flag. It operates on the decoded VM data embedded in the script; reproducing the runtime trace from the challenge ELF is a separate step.

```bash
python solve.py
```

### analysis: Result

The binary reports Correct for the flag followed by seven 0x07 padding bytes. The flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `intmod-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/intmod-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
