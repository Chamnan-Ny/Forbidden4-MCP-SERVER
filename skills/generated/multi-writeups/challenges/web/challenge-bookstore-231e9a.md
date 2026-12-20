---
id: challenge-bookstore-231e9a
name: BookStore (236dd1)
description: write-up for Tryhackme room bookstore Difficulty Level - Medium Start with Nmap scan then run gobuster on all ports go though the website and find the hidden hint, some are inside source view, which are So now we are aware of "/api/v1" vulnerable to LFI if we can read .bash\_history we can get PIN i try with "id" parameter it didn't work so need to FUZZ the parameter. with "show" parameter we can read the file. we got the PIN now we can unlock the console with is in port 5000, after unlock console we can get reverse shell. it is python interactive console you can use any python reverse shell c
category: web
triggers: [bookstore, lfi, unknown]
tools: [nmap, gobuster, python, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: munazzir-tryhackme-writeup-51404a5f297a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# BookStore

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `munazzir-tryhackme-writeup-51404a5f297a.json` (`TECH-E69B7EA4E3F454E3`)
**Source validation:** `imported`

## When to use

- BookStore
- lfi
- Unknown

## Steps

### 1. Privilege Escalation

we can see a binary in current folder also it is owned by root, if we can execute it without error can get root easily but problem is we don't know anything about it so download it to your local PC and analysis it using "Ghidra". if you don't have much knowledge about you can learn here. This is the most important detail about binary there are some hexadecimal we need to convert into decimal, you can do it here. if I'm correct we need to find the "local\_1c" XOR value, now we have all the detail Documented artifact: void main(void) { long in_FS_OFFSET; uint local_1c; uint local_18; uint local_14; long local_10; local_10 = *(long *)(in_FS_OFFSET + 0x28); setuid(0); local_18 = 0x5db3; puts("What\'s The Magic Number?!"); __isoc99_scanf(&DAT_001008ee,&local_1c); local_14 = local_1c ^ 0x1116 ^ local_18; if (local_14 == 0x5dcd21f4) { system("/bin/bash -p"); } else { puts("Incorrect Try Harder"); } if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) { /* WARNING: Subroutine does not return */ __s

### 2. Privilege Escalation (command 2)

we can see a binary in current folder also it is owned by root, if we can execute it without error can get root easily but problem is we don't know anything about it so download it to your local PC and analysis it using "Ghidra". if you don't have much knowledge about you can learn here. This is the most important detail about binary there are some hexadecimal we need to convert into decimal, you can do it here. if I'm correct we need to find the "local\_1c" XOR value, now we have all the detail Documented artifact: local_14 = 0x5dcd21f4 = 1573724660 local_18 = 0x5db3 = 23987 = 0x1116 = 4374 local_14 = local_1c ^ 0x1116 ^ 0x5db3

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
