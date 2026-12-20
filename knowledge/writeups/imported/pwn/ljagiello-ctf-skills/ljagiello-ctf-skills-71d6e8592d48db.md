# CTF Pwn - Sandbox Escape and Restricted Environments - Custom VM swap Pointer Self-Overwrite (HITCON 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DB8F06D6215E981`
> Repository: ljagiello/ctf-skills
> Original path: ctf-pwn/sandbox-escape.md
> Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/sandbox-escape.md#fusecuse-character-device-exploitation
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A custom VM exposes a swap(a, b) instruction that reads two stack indices relative to the saved sp. If the VM never validates that sp_nxt is within bounds, calling swap(-1, 0) or swap(-2, -1) addresses the internal sp_nxt itself and exchanges it with a stack slot. Subsequent instructions then operate on arbitrary memory.

## Concept

A custom VM exposes a swap(a, b) instruction that reads two stack indices relative to the saved sp. If the VM never validates that sp_nxt is within bounds, calling swap(-1, 0) or swap(-2, -1) addresses the internal sp_nxt itself and exchanges it with a stack slot. Subsequent instructions then operate on arbitrary memory.

## Objective

Apply the documented Custom VM swap Pointer Self-Overwrite (HITCON 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- s: Exploitation: Privilege escalation via passwd modification: 1. Make /etc/passwd writable via the backdoor 2. Replace root line with root::0:0:root:/root:/bin/sh (no password) 3.
- FUSE/CUSE Character Device Exploitation
- File descriptor redirection (no reverse shell needed): Avoids firewall issues with outbound connections Works when you have command exec but limited chars
- Shell Tricks
- When a service allows writing to arbitrary files at arbitrary offsets, target /proc/self/mem for code injection:
- Write-Anywhere via /proc/self/mem (BSidesSF 2025)
- A custom VM exposes a swap(a, b) instruction that reads two stack indices relative to the saved sp. If the VM never validates that sp_nxt is within bounds, calling swap(-1, 0) or s
- Custom VM swap Pointer Self-Overwrite (HITCON 2018)

## Tools

file, python, pwntools

## Phases

### analysis: Recognize Custom VM swap Pointer Self-Overwrite (HITCON 2018)

A custom VM exposes a swap(a, b) instruction that reads two stack indices relative to the saved sp. If the VM never validates that sp_nxt is within bounds, calling swap(-1, 0) or swap(-2, -1) addresses the internal sp_nxt itself and exchanges it with a stack slot. Subsequent instructions then operate on arbitrary memory.

### exploitation: Custom VM swap Pointer Self-Overwrite (HITCON 2018)

Apply the documented custom vm swap pointer self-overwrite (hitcon 2018) technique with challenge-specific parameters and inspect the result.

**Expected:** swap(-1, 0)     # treats &sp_nxt as stack[-1]; swaps sp_nxt  stack[0]
# sp_nxt now points wherever stack[0] used to; writes go anywhere

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-pwn/sandbox-escape.md`
- Commit: `b616f89fcc3ffe8a40fbb086429a3db2a3df0b32`
- URL: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/sandbox-escape.md#fusecuse-character-device-exploitation
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/sandbox-escape.md
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/sandbox-escape.md#shell-tricks
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/sandbox-escape.md#write-anywhere-via-procselfmem-bsidessf-2025
- Source: https://github.com/ljagiello/ctf-skills/blob/b616f89fcc3ffe8a40fbb086429a3db2a3df0b32/ctf-pwn/sandbox-escape.md#custom-vm-swap-pointer-self-overwrite-hitcon-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
