# Leaking libc - template

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DF36D7CFF261506E`
> Repository: shishirsub10/hacktricks
> Original path: binary-exploitation/rop-return-oriented-programing/ret2lib/rop-leaking-libc-address/rop-leaking-libc-template.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/rop-return-oriented-programing/ret2lib/rop-leaking-libc-address/rop-leaking-libc-template.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** Unknown
**Difficulty:** 

## Description

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. {% endcode %}

## Concept

Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. {% endcode %}

## Objective

Reproduce the documented solution for Leaking libc - template and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- MAIN\_PLT = elf.symbols\['main'] not found
- MAIN\_PLT = elf.symbols\['main'] not found (command 2)
- sh: 1: %s%s%s%s%s%s%s%s: not found

## Tools

python, pwntools, gdb, objdump

## Phases

### analysis: MAIN\_PLT = elf.symbols\['main'] not found

If the "main" symbol does not exist (probably because it's a stripped binary). Then you can just find where is the main code: and set the address manually:

```python
objdump -d vuln_binary | grep "\.text"
Disassembly of section .text:
0000000000401080 :
```

### analysis: MAIN\_PLT = elf.symbols\['main'] not found (command 2)

If the "main" symbol does not exist (probably because it's a stripped binary). Then you can just find where is the main code: and set the address manually:

```python
MAIN_PLT = 0x401080
```

### analysis: `sh: 1: %s%s%s%s%s%s%s%s: not found`

If you find this error after creating all the exploit: sh: 1: %s%s%s%s%s%s%s%s: not found Try to subtract 64 bytes to the address of "/bin/sh": {% embed url="https://websec.nl/" %} Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of

```python
BINSH = next(libc.search("/bin/sh")) - 64
```

### analysis: MAIN\_PLT = elf.symbols\['main'] not found

If the "main" symbol does not exist (probably because it's a stripped binary). Then you can just where is the main code: and set the address manually:

```python
objdump -d vuln_binary | grep "\.text"
Disassembly of section .text:
0000000000401080 :
```

### analysis: MAIN\_PLT = elf.symbols\['main'] not found (command 2)

If the "main" symbol does not exist (probably because it's a stripped binary). Then you can just where is the main code: and set the address manually:

```python
MAIN_PLT = 0x401080
```

### analysis: `sh: 1: %s%s%s%s%s%s%s%s: not found`

If you find this error after creating all the exploit: sh: 1: %s%s%s%s%s%s%s%s: not found Try to subtract 64 bytes to the address of "/bin/sh": Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord gro

```python
BINSH = next(libc.search("/bin/sh")) - 64
```

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `binary-exploitation/rop-return-oriented-programing/ret2lib/rop-leaking-libc-address/rop-leaking-libc-template.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/rop-return-oriented-programing/ret2lib/rop-leaking-libc-address/rop-leaking-libc-template.md
- Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/reversing-and-exploiting/linux-exploiting-basic-esp/stack-overflow/ret2lib/rop-leaking-libc-address/rop-leaking-libc-template.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
