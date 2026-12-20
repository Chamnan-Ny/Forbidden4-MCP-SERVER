# CTF Reverse - Tools Reference - boolector SMT2 for Custom Hash Reversal (OTW Advent 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-83AD46D35F90F31A`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/tools.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools.md#risc-v-binary-analysis-ehax-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Custom hash functions built from bit operations fall to SMT solvers. boolector's QF_BV (bitvector) logic is noticeably faster than Z3 for such instances. Translate the hash into SMT2 directly, assert the output, and solve for the input.

## Concept

Custom hash functions built from bit operations fall to SMT solvers. boolector's QF_BV (bitvector) logic is noticeably faster than Z3 for such instances. Translate the hash into SMT2 directly, assert the output, and solve for the input.

## Objective

Apply the documented boolector SMT2 for Custom Hash Reversal (OTW Advent 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- (iguessbro): Statically linked, stripped RISC-V ELF binary. Can't run natively on x86.
- RISC-V Binary Analysis (EHAX 2026)
- Interactive disassembler/decompiler with rapid community growth.
- Binary Ninja
- dogbolt.org runs multiple decompilers simultaneously on the same binary and shows results side-by-side.
- Decompiler Comparison with dogbolt.org
- Custom hash functions built from bit operations fall to SMT solvers. boolector's QF_BV (bitvector) logic is noticeably faster than Z3 for such instances. Translate the hash into SM
- boolector SMT2 for Custom Hash Reversal (OTW Advent 2018)

## Tools

python, ghidra, curl, file, radare2, z3

## Phases

### analysis: Recognize boolector SMT2 for Custom Hash Reversal (OTW Advent 2018)

Custom hash functions built from bit operations fall to SMT solvers. boolector's QF_BV (bitvector) logic is noticeably faster than Z3 for such instances. Translate the hash into SMT2 directly, assert the output, and solve for the input.

### exploitation: boolector SMT2 for Custom Hash Reversal (OTW Advent 2018)

Apply the documented boolector smt2 for custom hash reversal (otw advent 2018) technique with challenge-specific parameters and inspect the result.

Documented artifact:
(set-logic QF_BV)
(declare-fun input () (_ BitVec 64))
(assert (bvuge input #x0000000020202020))   ; printable lower bound
(assert (bvule input #x000000007e7e7e7e))   ; printable upper bound

; Emit the hash function as bvxor/bvrol/bvadd chains
(define-fun hash ((x (_ BitVec 64))) (_ BitVec 64) ...)
(assert (= (hash input) #xdeadbeefcafef00d))
(check-sat) (get-model)

### analysis: boolector SMT2 for Custom Hash Reversal (OTW Advent 2018) (implementation 2)

Apply the documented boolector smt2 for custom hash reversal (otw advent 2018) technique with challenge-specific parameters and inspect the result.

```bash
boolector -m --output-format=smt2 hash.smt2
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/tools.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools.md#risc-v-binary-analysis-ehax-2026
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools.md#binary-ninja
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools.md#decompiler-comparison-with-dogboltorg
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/tools.md#boolector-smt2-for-custom-hash-reversal-otw-advent-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
