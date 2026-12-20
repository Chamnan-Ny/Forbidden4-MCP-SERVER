# Sentinel Gateway / rev-obs-flow

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1945D6EC395BB50E`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Reverse Engineering/Obfuscated Flow/Obfuscated Flow.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Obfuscated%20Flow/Obfuscated%20Flow.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

rev-obs-flow.zip contains an x86-64 ELF named challenge. It prints a “hiCTF Sentinel Gateway” banner and asks for a passkey. Archive SHA-256: The main function is at 0x4010c0. Its control flow is flattened around a dispatcher, and the input checks use modular arithmetic instead of a single plaintext comparison.

## Concept

rev-obs-flow.zip contains an x86-64 ELF named challenge. It prints a “hiCTF Sentinel Gateway” banner and asks for a passkey. Archive SHA-256: The main function is at 0x4010c0. Its control flow is flattened around a dispatcher, and the input checks use modular arithmetic instead of a single plaintext comparison.

## Objective

Reproduce the documented solution for Sentinel Gateway / rev-obs-flow and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recovery
- Running the checker on the Mac
- Verification

## Tools

strings, file, radare2

## Phases

### exploitation: Recovery

The initial inspection used file, strings, and radare2. Useful commands were: The entry checks require a 46-byte string beginning with <REDACTED_FLAG>. The 39 interior bytes are read in four-byte little-endian groups; the final group also contains the closing brace. The dispatcher tables around 0x4030e0 distinguish successful states from deliberately invalid ...badc0d states. Following the conditions feeding those tables is more useful than treating every flattened branch as an independ

```bash
r2 -2 -Aqc 'afl; iz; pdc @ main' challenge
r2 -2 -qc 'pxw 192 @ 0x4030e0; px 128 @ 0x4031a0' challenge
```

**Expected:** y² = x³ + 0x20a6e*x + 0x30730db7  (mod 1000000007)

### analysis: Running the checker on the Mac

The original solution used a small x86-64 loader because the supplied executable was an ELF rather than a macOS executable. The loader: 1. Mapped the ELF segments at their original virtual addresses. 2. Connected the imported C functions, including strncmp, puts, strlen, printf, fgets, and fflush. 3. Connected the stdin and stdout globals. 4. Called the original main at 0x4010c0. It did not patch the passkey predicates. The preserved source is loader.c and expects the executable at work/obs-flow

```bash
clang -arch x86_64 -O2 -Wl,-no_pie -Wl,-pagezero_size,0x1000 \
  -o work/obs-flow/loader work/obs-flow/loader.c
printf '%s\n' '<REDACTED_FLAG>' \
  | work/obs-flow/loader
```

### analysis: Verification

The unmodified checker logic returned: The otherwise identical candidate containing ell1pt1c returned [-] Access Denied. This distinguishes a working passkey from a plausible phrase. Source chat: “Locate the file in Downloads”, 01a18d2d-f089-7cc3-97b8-51e3533733b3. Contest submission was not recorded.

**Expected:** [+] ACCESS GRANTED! Passkey verified.
[+] Flag: <REDACTED_FLAG>

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Reverse Engineering/Obfuscated Flow/Obfuscated Flow.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Obfuscated%20Flow/Obfuscated%20Flow.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
