---
id: challenge-leaking-libc-template-2b2fce
name: Leaking libc - template
description: Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord group or the telegram group or follow us on Twitter 🐦 @hacktricks_live. Share your hacking tricks by submitting PRs to the HackTricks and HackTricks Cloud github repos. {% endcode %}
category: pwn
triggers: [leaking libc - template, rop, unknown, leaking, libc, template]
tools: [python, pwntools, gdb, objdump]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: shishirsub10-hacktricks-bc888ec9d0d9
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Leaking libc - template

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `shishirsub10-hacktricks-bc888ec9d0d9.json` (`TECH-DF36D7CFF261506E`)
**Source validation:** `imported`

## When to use

- Leaking libc - template
- rop
- Unknown

## Steps

### 1. MAIN\_PLT = elf.symbols\['main'] not found

If the "main" symbol does not exist (probably because it's a stripped binary). Then you can just find where is the main code: and set the address manually:

```python
objdump -d vuln_binary | grep "\.text"
Disassembly of section .text:
0000000000401080 :
```

### 2. MAIN\_PLT = elf.symbols\['main'] not found (command 2)

If the "main" symbol does not exist (probably because it's a stripped binary). Then you can just find where is the main code: and set the address manually:

```python
MAIN_PLT = 0x401080
```

### 3. `sh: 1: %s%s%s%s%s%s%s%s: not found`

If you find this error after creating all the exploit: sh: 1: %s%s%s%s%s%s%s%s: not found Try to subtract 64 bytes to the address of "/bin/sh": {% embed url="https://websec.nl/" %} Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of

```python
BINSH = next(libc.search("/bin/sh")) - 64
```

### 4. MAIN\_PLT = elf.symbols\['main'] not found

If the "main" symbol does not exist (probably because it's a stripped binary). Then you can just where is the main code: and set the address manually:

```python
objdump -d vuln_binary | grep "\.text"
Disassembly of section .text:
0000000000401080 :
```

### 5. MAIN\_PLT = elf.symbols\['main'] not found (command 2)

If the "main" symbol does not exist (probably because it's a stripped binary). Then you can just where is the main code: and set the address manually:

```python
MAIN_PLT = 0x401080
```

### 6. `sh: 1: %s%s%s%s%s%s%s%s: not found`

If you find this error after creating all the exploit: sh: 1: %s%s%s%s%s%s%s%s: not found Try to subtract 64 bytes to the address of "/bin/sh": Learn AWS hacking from zero to hero with htARTE (HackTricks AWS Red Team Expert)! Other ways to support HackTricks: If you want to see your company advertised in HackTricks or download HackTricks in PDF Check the SUBSCRIPTION PLANS! Get the official PEASS & HackTricks swag Discover The PEASS Family, our collection of exclusive NFTs Join the 💬 Discord gro

```python
BINSH = next(libc.search("/bin/sh")) - 64
```

## Placeholders to review

`MAIN_PLT`, `BINSH`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
