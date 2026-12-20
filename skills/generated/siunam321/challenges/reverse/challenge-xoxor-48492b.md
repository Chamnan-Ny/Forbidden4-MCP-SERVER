---
id: challenge-xoxor-48492b
name: Xoxor
description: 230 solves / 50 points Difficulty: Easy Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: reverse
triggers: [xoxor, decompilation, pwnme 2023 8 bits]
tools: [python, strings, file]
artifacts: [.so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-df4d2a622de7
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# Xoxor

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-df4d2a622de7.json` (`TECH-79EB9CD772267FC7`)
**Source validation:** `imported`

## When to use

- Xoxor
- decompilation
- PwnMe 2023 8 Bits

## Steps

### 1. Find the flag

In this challenge, we can download a file: It's an ELF 64-bit executable. Let's try to run that: As you can see, it requires a correct password. Now, we can fire up Ghidra to decompile the executable: After decompiled, we see function FUN_00101268(): This looks like the main() function. In here, there are 2 interesting strings: Those 2 strings and it's length are being parsed to function FUN_001011e9(): This function will XOR those 2 strings. That being said, we can find the correct password by

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/Xoxor)-[2023.05.06|14:15:09(HKT)]
└> file xoxor
xoxor: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=3570981d58a4391cef708c82da49d36aa043ee90, for GNU/Linux 3.2.0, stripped
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/Xoxor)-[2023.05.06|14:15:11(HKT)]
└> chmod +x xoxor
```

**Expected:** we see function FUN_00101268(): This looks like the main() function.

### 2. Find the flag (command 2)

In this challenge, we can download a file: It's an ELF 64-bit executable. Let's try to run that: As you can see, it requires a correct password. Now, we can fire up Ghidra to decompile the executable: After decompiled, we see function FUN_00101268(): This looks like the main() function. In here, there are 2 interesting strings: Those 2 strings and it's length are being parsed to function FUN_001011e9(): This function will XOR those 2 strings. That being said, we can find the correct password by

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/Xoxor)-[2023.05.06|14:15:14(HKT)]
└> ./xoxor
Hello! In order to access the shopping panel, please insert the password and do not cheat this time:
idk
Please excuse us, only authorized persons can access this panel.
```

**Expected:** we see function FUN_00101268(): This looks like the main() function.

### 3. Find the flag (command 3)

In this challenge, we can download a file: It's an ELF 64-bit executable. Let's try to run that: As you can see, it requires a correct password. Now, we can fire up Ghidra to decompile the executable: After decompiled, we see function FUN_00101268(): This looks like the main() function. In here, there are 2 interesting strings: Those 2 strings and it's length are being parsed to function FUN_001011e9(): This function will XOR those 2 strings. That being said, we can find the correct password by

```bash
┌[siunam♥earth]-(~/ctf/PwnMe-2023-8-bits/Reverse/Xoxor)-[2023.05.06|14:16:22(HKT)]
└> ghidra
```

**Expected:** we see function FUN_00101268(): This looks like the main() function.

## Placeholders to review

`HKT`, `LSB`, `SYSV`, `GNU`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
