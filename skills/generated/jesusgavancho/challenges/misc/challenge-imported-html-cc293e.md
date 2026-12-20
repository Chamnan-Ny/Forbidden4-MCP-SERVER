---
id: challenge-imported-html-cc293e
name: Imported HTML
description: Public ctf 11 write-up for Imported HTML.
category: misc
triggers: [imported html, encoding, ctf 11, imported, html]
tools: [netcat, python, pwntools, gdb, file, john, openssl]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-012f152e0f63
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-012f152e0f63.json` (`TECH-E49FEE01E45E61FF`)
**Source validation:** `imported`

## When to use

- Imported HTML
- encoding
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: # Exploit I plan to write the string /bin/sh into .data and then call system() . Now I just need to find some addresses, and I have an exploit. In `gdb`, I’ll disassemble main:

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Also, we can use `ropper` as `POP RDI gadget`

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: The gadget at `0x40120b` looks perfect. Then we can write the exploited script here: Phase 1: Leak the real address of `puts@GLIBC` to calculate the base address of `libc`. Phase 2: Calculate the address of the /bin/sh string, construct the `ROP` chain of `system("/bin/sh")`, and execute the shell.

### 4. Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** Then we can get the shell as `user`

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** There was nothing on this box. No python, no `python3`, no `nc`. But ssh was listening, so I put my public key in the authorized_keys file, then connected via ssh and got a full shell:

### 6. Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** Then we can use `ssh` to connect it

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
