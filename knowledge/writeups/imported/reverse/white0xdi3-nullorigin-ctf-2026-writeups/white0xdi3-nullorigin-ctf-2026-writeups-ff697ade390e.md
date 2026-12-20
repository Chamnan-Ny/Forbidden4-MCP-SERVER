# 21-cinder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-80E89470A5A74DEF`
> Repository: White0xdi3/NullOrigin-CTF-2026-Writeups
> Original path: rev/21-cinder.md
> Source: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/rev/21-cinder.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

The binary verifies candidates by checking A·x == b over GF(2), where A is generated at runtime and never stored, and the unique solution x to that system *is* the flag. There is no comparison against a precomputed answer anywhere in the program. That system isn't solved in one step — it's the last of a chain of five: Each layer's seed is SHA256(DOMAIN | stage | k | t_{k-1} | source_k), where t is a running transcript that folds in every previous solution *and* every measurement taken along the way. Layer k literally cannot be constructed until layer k-1 has been solved — the five layers must be walked in order; there's no shortcut from having partial information about several of them at onc

## Concept

Computed, not stored, control flow. The real entry redirect is an FNV-1a hash of the binary's own code, masked and jumped to — there is no static jump table entry for a disassembler to find. Overlapping instruction encoding. The same five bytes decode as two different instructions depending on which byte you land on, so a disassembly pass that starts at the "obvious" boundary reads the wrong one. Opaque predicate on SHA-256. SHA-256(matrix_buf[0:32]) vs a baked digest between the walk and the matrix step stalls symbolic execution outright — z3 cannot invert SHA-256, so a symbolic solver can't reason past this branch and has to fall back to concrete execution. Fully stripped binary. No local

## Objective

Reproduce the documented solution for 21-cinder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The mechanism
- The break

## Tools

python, gdb, strings, hashcat, z3

## Phases

### analysis: The mechanism

The binary verifies candidates by checking A·x == b over GF(2), where A is generated at runtime and never stored, and the unique solution x to that system *is* the flag. There is no comparison against a precomputed answer anywhere in the program. That system isn't solved in one step — it's the last of a chain of five: Each layer's seed is SHA256(DOMAIN | stage | k | t_{k-1} | source_k), where t is a running transcript that folds in every previous solution *and* every measurement taken along the

Documented artifact:
A1.x1 = b1  ->  seed(A2)  ->  A2.x2 = b2  ->  ...  ->  A5.x5 = b5,   x5 = flag

### analysis: The break

Reproduce the pointer walk to recover A1, read b1 from the binary, and run GF(2) Gaussian elimination — then repeat for each subsequent layer, using the previous layer's solution to seed the next. In practice this was solved with a Python script that reproduces the runtime derivation for each layer and runs GF(2) elimination in sequence, recovering the flag from the shipped artifact in about 0.11s of elimination and 1.70s end to end. Layer 3's opcode table is decrypted under a key derived from t

```bash
hashcat -a 6 -m 1800 cinder.shadow vocab.txt '78?d?d?d?1' \
        -1 '!@#$%&' -j 'c' -w 4 --hwmon-temp-abort 95
```

**Expected:** output* of sha512crypt, never from a plaintext password — so a candidate password can only be tested by paying one full 5,000-round sha512crypt, not a cheap SHA-256 over the guess.

## Source

- Repository: `White0xdi3/NullOrigin-CTF-2026-Writeups`
- Path: `rev/21-cinder.md`
- Commit: `fe40f7056c249e9f04e57e76e84496a463c49796`
- URL: https://github.com/White0xdi3/NullOrigin-CTF-2026-Writeups/blob/fe40f7056c249e9f04e57e76e84496a463c49796/rev/21-cinder.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
