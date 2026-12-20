# 14 — Tokyo's Locker

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D79E5501F3E850FF`
> Repository: KuantumKnight/ZeroDayHeist_CTF_Writeups
> Original path: 14-tokyos-locker.md
> Source: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/14-tokyos-locker.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** easy

## Description

Before entering the Royal Mint, Tokyo secured a weapons locker. Investigators recovered the locker software and need to reverse the program to unlock it.

## Concept

Before entering the Royal Mint, Tokyo secured a weapons locker. Investigators recovered the locker software and need to reverse the program to unlock it.

## Objective

Reproduce the documented solution for 14 — Tokyo's Locker and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Binary Recon
- Step 2 — Static String Extraction with radare2
- Step 3 — Understand the Program Flow (for context)

## Tools

strings, file, radare2

## Phases

### recon: Step 1 — Binary Recon

Always start with file to confirm architecture and format before loading into any tool. An x86-64 Windows console binary — straightforward static analysis territory.

```bash
file Tokyo_locker.exe
Tokyo_locker.exe: PE32+ executable (console) x86-64, for MS Windows
                  Compiled with GCC 15-win32 (MinGW toolchain)
```

### analysis: Step 2 — Static String Extraction with radare2

The fastest first move against any binary: dump all strings from the data sections. The flag was stored as a plaintext literal in the .rdata section. No obfuscation was applied to the flag string itself — it exists independently of the password-check logic.

```bash
r2> iz    # list strings in data sections

vaddr=0x140013000  "Tokyo's Locker"
vaddr=0x140013018  "Enter Password:"
vaddr=0x140013030  "\nAccess Granted"
vaddr=0x140013038  "0Day-<REDACTED_FLAG>"   ← FLAG
vaddr=0x140013060  "\nAccess Denied"
```

### analysis: Step 3 — Understand the Program Flow (for context)

The flag string at 0x140013038 is printed on success, but it was also readable directly from the binary without ever executing or cracking the password — a common beginner-to-intermediate RE oversight by challenge authors.

Documented artifact:
main() pseudocode:
  1. puts("Tokyo's Locker")
  2. puts("Enter Password:")
  3. scanf("%49s", user_input)
  4. decode(user_input)          → transforms input
  5. strcmp(decoded, stored_key) → compare against expected key
  6. match  → print flag
     no match → "Access Denied"

## Lessons Learned

- iz is your first move — always dump data-section strings before disassembling anything.
- Flag storage ≠ flag protection — printing a flag on success doesn't mean the flag is hidden.
- It may still be in plaintext in .rdata.
- MinGW binaries are RE-friendly — GCC-compiled Windows binaries typically have minimal obfuscation and clean symbol names.

## Source

- Repository: `KuantumKnight/ZeroDayHeist_CTF_Writeups`
- Path: `14-tokyos-locker.md`
- Commit: `40f26f6d424b61daf51dc8da24390e54bd47e94a`
- URL: https://github.com/KuantumKnight/ZeroDayHeist_CTF_Writeups/blob/40f26f6d424b61daf51dc8da24390e54bd47e94a/14-tokyos-locker.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
