# Linker Lite

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CE48CF12FC6EA605`
> Repository: AymenBoukadida/wolvctf-2026-pwn
> Original path: 06-linker-lite/README.md
> Source: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/06-linker-lite/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Wolvctf 2026 Pwn
**Difficulty:** 

## Description

load_plugin() reads 0x100 bytes into a 64-byte stack buffer, so the saved return address can be overwritten. The binary has no win function and no address leak. Partial RELRO leaves the linker tables writable, so ret2dlresolve still works.

## Concept

load_plugin() reads 0x100 bytes into a 64-byte stack buffer, so the saved return address can be overwritten. The binary has no win function and no address leak. Partial RELRO leaves the linker tables writable, so ret2dlresolve still works.

## Objective

Reproduce the documented solution for Linker Lite and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploit

## Tools

netcat

## Phases

### exploitation: Exploit

First overflow into a ROP chain that calls read(0, 0x404500, 0x100). Use it to write a fake symbol, fake relocation, and the string cat /flag into bss. Then jump to PLT0 with a forged relocation index. The dynamic linker resolves the fake entry and calls system("cat /flag"). One extra ret is needed before read@plt.

## Source

- Repository: `AymenBoukadida/wolvctf-2026-pwn`
- Path: `06-linker-lite/README.md`
- Commit: `2de6d96e78af4891940332612d4f21b1dd64ed49`
- URL: https://github.com/AymenBoukadida/wolvctf-2026-pwn/blob/2de6d96e78af4891940332612d4f21b1dd64ed49/06-linker-lite/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
