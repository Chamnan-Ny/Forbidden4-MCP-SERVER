# CTF Reverse - Competition-Specific Patterns (Part 3) - Syscall Side-Effect Memory Corruption (Hack.lu 2015)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A6F68B5D83158EB4`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns-ctf-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#syscall-side-effect-memory-corruption-hacklu-2015
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The rt_sigprocmask syscall writes a sigset_t structure to its output pointer. When input parsing passes a pointer near a security-critical variable:

## Concept

Apply the documented Syscall Side-Effect Memory Corruption (Hack.lu 2015) technique when a challenge shows the same pattern.

## Objective

Apply the documented Syscall Side-Effect Memory Corruption (Hack.lu 2015) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- The rt_sigprocmask syscall writes a sigset_t structure to its output pointer. When input parsing passes a pointer near a security-critical variable:
- Syscall Side-Effect Memory Corruption (Hack.lu 2015)

## Phases

### analysis: Recognize Syscall Side-Effect Memory Corruption (Hack.lu 2015)

The rt_sigprocmask syscall writes a sigset_t structure to its output pointer. When input parsing passes a pointer near a security-critical variable:

### exploitation: Syscall Side-Effect Memory Corruption (Hack.lu 2015)

Apply the documented syscall side-effect memory corruption (hack.lu 2015) technique with challenge-specific parameters and inspect the result.

```c
// Memory layout (no ASLR):
// 0x603390: input_buffer[4]
// 0x603394: security_check_var

// Input ':' triggers: rt_sigprocmask(SIG_BLOCK, NULL, (sigset_t*)0x603397, ...)
// This zeros bytes at 0x603397+, corrupting security_check_var's high bytes
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns-ctf-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-reverse/patterns-ctf-3.md#syscall-side-effect-memory-corruption-hacklu-2015

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
