# Manual Checker — Assembly

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1361C28988C3DCA6`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/reverse/Manual Checker — Assembly.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/reverse/Manual%20Checker%20—%20Assembly.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** EACAS
**Difficulty:** 

## Description

A paranoid programmer didn't trust library functions. Instead, they built a custom character-by-character flag verifier — slow, stubborn, and full of personality. No obvious strings will save you here. Time to dive into the assembly and outsmart their homemade logic. Files: easy2.zip → easy2 (ELF 64-bit LSB executable, x86-64, statically linked, not stripped)

## Concept

A paranoid programmer didn't trust library functions. Instead, they built a custom character-by-character flag verifier — slow, stubborn, and full of personality. No obvious strings will save you here. Time to dive into the assembly and outsmart their homemade logic. Files: easy2.zip → easy2 (ELF 64-bit LSB executable, x86-64, statically linked, not stripped)

## Objective

Reproduce the documented solution for Manual Checker — Assembly and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Initial Recon
- 3. The `check` Function — Custom Character Verifier
- Flag

## Tools

strings, file

## Phases

### recon: 1. Initial Recon

No flag string in .rodata — unlike its sibling [[Password Hunter — Strings]], the flag is baked into the code as comparison constants.

```bash
file easy2
easy2: ELF 64-bit LSB executable, x86-64, version 1 (GNU/Linux), statically linked, not stripped

strings easy2 | grep -iE 'flag|success|incorrect'
Enter flag:
Success! Flag accepted.
Incorrect.
```

### analysis: 3. The `check` Function — Custom Character Verifier

The check function at 0x401905 implements a manual character-by-character comparison — each byte of the input is loaded, compared against a hardcoded hex value, and branches to 0x4019fa (return 0, failure) if any mismatch is found. If all checks pass, it returns 1 (success). Each character check follows the same pattern: 1. Load byte from buffer at offset N 2. Compare with a hex constant 3. Jump to failure if not equal

```asm
check:
  401905:  endbr64
  401909:  push   %rbp
  40190a:  mov    %rsp,%rbp
  40190d:  mov    %rdi,-0x8(%rbp)        ; buffer pointer

  ; Position 0: 'E' = 0x45
  401915:  movzbl (%rax),%eax
  401918:  cmp    $0x45,%al
  40191a:  jne    4019fa                  ; return 0 if mismatch

  ; Position 1: 'A' = 0x41
  401928:  movzbl (%rax),%eax
  40192b:  cmp    $0x41,%al
  40192d:  jne    4019fa

  ; ... repeats for each character ...
```

**Expected:** return 0, failure) if any mismatch is found.

### flag_recovery: Flag

[REDACTED]*

**Expected:** [REDACTED]

## Lessons Learned

- Homemade verifiers are just serialized comparisons — a "custom" check function is often nothing more than repeated cmp/jne pairs with hardcoded constants.
- The flag doesn't have to be in .rodata — constants embedded in code are invisible to strings but trivially readable in a disassembler.
- Pattern recognition in assembly — one repeated check pattern is enough to extract all 14 characters from the hex constants.
- endbr64 prologue — a signature of CET (Control-flow Enforcement Technology); harmless, but worth recognizing so it doesn't confuse the analysis.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/reverse/Manual Checker — Assembly.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/reverse/Manual%20Checker%20—%20Assembly.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
