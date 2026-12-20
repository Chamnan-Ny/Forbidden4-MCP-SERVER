# CTF Reverse - Anti-Analysis CTF Writeups - SIGILL Handler for Execution Mode Switching (Hack.lu 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EEBF0E30E0264409`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/anti-analysis-ctf.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/anti-analysis-ctf.md#sigill-handler-for-execution-mode-switching-hacklu-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Binaries may install SIGILL (illegal instruction) handlers to switch between x86 and x86-64 execution modes or implement custom opcode dispatch:

## Concept

Apply the documented SIGILL Handler for Execution Mode Switching (Hack.lu 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented SIGILL Handler for Execution Mode Switching (Hack.lu 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Binaries may install SIGILL (illegal instruction) handlers to switch between x86 and x86-64 execution modes or implement custom opcode dispatch:
- SIGILL Handler for Execution Mode Switching (Hack.lu 2015)

## Tools

gdb, strace

## Phases

### analysis: Recognize SIGILL Handler for Execution Mode Switching (Hack.lu 2015)

Binaries may install SIGILL (illegal instruction) handlers to switch between x86 and x86-64 execution modes or implement custom opcode dispatch:

### exploitation: SIGILL Handler for Execution Mode Switching (Hack.lu 2015)

Apply the documented sigill handler for execution mode switching (hack.lu 2015) technique with challenge-specific parameters and inspect the result.

```c
// Signal handler decodes "illegal" instructions as custom opcodes
void sigill_handler(int sig, siginfo_t *info, void *ucontext) {
    ucontext_t *ctx = (ucontext_t *)ucontext;
    unsigned char *pc = (unsigned char *)ctx->uc_mcontext.gregs[REG_RIP];
    // Decode custom opcode from bytes at PC
    // Advance PC past the custom instruction
    ctx->uc_mcontext.gregs[REG_RIP] += opcode_length;
}
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/anti-analysis-ctf.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/anti-analysis-ctf.md#sigill-handler-for-execution-mode-switching-hacklu-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
