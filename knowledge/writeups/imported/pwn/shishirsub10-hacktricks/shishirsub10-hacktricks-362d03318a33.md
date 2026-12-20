# Pwn asm

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AD1CA1F03EF29FB4`
> Repository: shishirsub10/hacktricks
> Original path: exploiting/tools/pwntools.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/exploiting/tools/pwntools.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos.

## Objective

Reproduce the documented solution for Pwn asm and recover the flag.

## Prerequisites

- Install: pip3 install pwntools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, gdb, checksec, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
pip3 install pwntools
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
pwn asm "jmp esp" 
pwn asm -i

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
pwn checksec

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** pwn cyclic 3000
pwn cyclic -l faad

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** pwn debug --exec /bin/bash
pwn debug --pid 1234
pwn debug --process bash

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
pwn disablenx

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `exploiting/tools/pwntools.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/exploiting/tools/pwntools.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
