---
id: challenge-index-f6b24c
name: index (02c4c2)
description: This post uses rizin for dynamic analysis. And pwntools python package is useful for binary exploitation.
category: pwn
triggers: [index, buffer_overflow, unknown]
tools: [python, pwntools, checksec, objdump, strings, file]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-ccf5626c3520
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# index

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-ccf5626c3520.json` (`TECH-A688AAF618E5A2B9`)
**Source validation:** `imported`

## When to use

- index
- buffer_overflow
- Unknown

## Steps

### 1. Security Properties

First check the executable properties. RELRO (stands for Relocation Read-Only) Partial RELRO - We can read/write the global offset table. Full RELRO - We can only read the global offset table. So we cannot overwrite GOT. STACK CANARY No canary found - It’s vulnerable to buffer overflow. NX (stands for Non-eXecutable segments) NX enabled - We cannot execute custom shellcode from the stack. PIE (stands for Position Independent Executable) No PIE - The binary always starts at same address.

```bash
checksec --file=./example
```

### 2. Disabling ASLR (Address Space Layout Randomization)

ASLR is a security technique involved in preventing exploitation of memory corruption vulnerabilities. 0 - The address space is NOT randomized. 1 - The address space is randomized. 2 - The address space is randomized, and data segment as well. To disable ASLR, run the following command.

```bash
cat /proc/sys/kernel/randomize_va_space
2
```

### 3. Disabling ASLR (Address Space Layout Randomization) (command 2)

ASLR is a security technique involved in preventing exploitation of memory corruption vulnerabilities. 0 - The address space is NOT randomized. 1 - The address space is randomized. 2 - The address space is randomized, and data segment as well. To disable ASLR, run the following command.

```bash
echo 0 | sudo tee /proc/sys/kernel/randomize_va_space
```

### 4. 4. Disassemble & Decompile Functions

If you want to decompile using “pdg” command as above, you need to install the “rizin-plugin-ghidra” so install it by running the following command.

```bash
sudo apt install rizin-plugin-ghidra
```

**Expected:** # Disassemble the function [0x0000]> pdf @ main [0x0000]> pd @ main # Disassemble the first 50 lines [0x0000]> pd 50 @ main # Decompile the function (the ghidra plugin required) [0x0000]> pdg @ main

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
