# CTF Reverse - Patterns & Techniques - Signal-Based Binary Exploration

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49B518B1EFDC7421`
> Repository: ljagiello/ctf-skills
> Original path: ctf-reverse/patterns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns.md#known-plaintext-xor-flag-prefix
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Signal Signal Little Star): Binary uses UNIX signals as a binary tree navigation mechanism.

## Concept

(Signal Signal Little Star): Binary uses UNIX signals as a binary tree navigation mechanism.

## Objective

Apply the documented Known-Plaintext XOR (Flag Prefix) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Encrypted bytes given; flag format known (e.g., 0xL4ugh{).
- Known-Plaintext XOR (Flag Prefix)
- (Spider's Curse): Input converted to hex, compared against hex constant.
- Hex-Encoded String Comparison
- (Signal Signal Little Star): Binary uses UNIX signals as a binary tree navigation mechanism.
- Signal-Based Binary Exploration

## Tools

python, strings, ghidra

## Phases

### analysis: Recognize Signal-Based Binary Exploration

(Signal Signal Little Star): Binary uses UNIX signals as a binary tree navigation mechanism.

### exploitation: Signal-Based Binary Exploration

Apply the documented signal-based binary exploration technique with challenge-specific parameters and inspect the result.

```c
// LD_PRELOAD interposer to log sigaction calls
int sigaction(int signum, const struct sigaction *act, ...) {
    if (act && (act->sa_flags & SA_SIGINFO))
        log("SET %d SA_SIGINFO=1\n", signum);
    return real_sigaction(signum, act, oldact);
}
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-reverse/patterns.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns.md#known-plaintext-xor-flag-prefix
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns.md#hex-encoded-string-comparison
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-reverse/patterns.md#signal-based-binary-exploration

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
