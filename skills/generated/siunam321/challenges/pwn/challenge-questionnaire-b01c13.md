---
id: challenge-questionnaire-b01c13
name: Questionnaire
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: pwn
triggers: [questionnaire, buffer_overflow, cyber apocalypse 2023]
tools: [netcat, python, gdb, checksec, file]
artifacts: [.zip, .so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-d0ce0bd1ed0d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Questionnaire

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-d0ce0bd1ed0d.json` (`TECH-3F6D05630AA0B465`)
**Source validation:** `imported`

## When to use

- Questionnaire
- buffer_overflow
- Cyber Apocalypse 2023

## Steps

### 1. Find the flag

In the challenge, we can download a file: Let's nc to the instance machine! We've found that it's a 64-bit ELF executable in file: It's dynamically linked: not stripped. In here, we can use pwntool's checksec to check memory protections: As you can see, NX is enabled. So it's vuln(). In the vuln() function, we see: So it's 0x20 bytes buffer, which is 32 in decimal. This gg() function is never called. In the vuln() function, we see: So it's fgets() function. 40 bytes. In here, we can use gdb to v

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Pwn/Questionnaire)-[2023.03.19|13:07:07(HKT)]
└> file pwn_questionnaire.zip
pwn_questionnaire.zip: Zip archive data, at least v2.0 to extract, compression method=deflate
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Pwn/Questionnaire)-[2023.03.19|13:07:08(HKT)]
└> unzip pwn_questionnaire.zip
Archive:  pwn_questionnaire.zip
  inflating: test.c
  inflating: test
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Pwn/Questionnaire)-[2023.03.19|13:07:18(HKT)]
└> file test test.c
test:   ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=5a83587fbda6ad7b1aeee2d59f027a882bf2a429, for GNU/Linux 3.2.0, not stripped
test.c: C source, ASCII text
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Pwn/Questionnaire)-[2023.03.19|13:08:02(HKT)] └> nc {target_ip} 32022 This is a simple questionnaire to get started with the basics. ◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉ ◉ ◉ ◉ When compiling C/C++ source code in Linux, an ELF (Executable and Linkable Format) file is created. ◉ ◉ The flags added when compiling can affect the binary in various ways, like the protections. ◉ ◉ Another th

### 2. Find the flag (command 2)

In the challenge, we can download a file: Let's nc to the instance machine! We've found that it's a 64-bit ELF executable in file: It's dynamically linked: not stripped. In here, we can use pwntool's checksec to check memory protections: As you can see, NX is enabled. So it's vuln(). In the vuln() function, we see: So it's 0x20 bytes buffer, which is 32 in decimal. This gg() function is never called. In the vuln() function, we see: So it's fgets() function. 40 bytes. In here, we can use gdb to v

```bash
┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Pwn/Questionnaire)-[2023.03.19|13:07:33(HKT)]
└> file test
test: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=5a83587fbda6ad7b1aeee2d59f027a882bf2a429, for GNU/Linux 3.2.0, not stripped
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Pwn/Questionnaire)-[2023.03.19|13:08:02(HKT)] └> nc {target_ip} 32022 This is a simple questionnaire to get started with the basics. ◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉ ◉ ◉ ◉ When compiling C/C++ source code in Linux, an ELF (Executable and Linkable Format) file is created. ◉ ◉ The flags added when compiling can affect the binary in various ways, like the protections. ◉ ◉ Another th

### 3. Find the flag (command 3)

In the challenge, we can download a file: Let's nc to the instance machine! We've found that it's a 64-bit ELF executable in file: It's dynamically linked: not stripped. In here, we can use pwntool's checksec to check memory protections: As you can see, NX is enabled. So it's vuln(). In the vuln() function, we see: So it's 0x20 bytes buffer, which is 32 in decimal. This gg() function is never called. In the vuln() function, we see: So it's fgets() function. 40 bytes. In here, we can use gdb to v

```bash
void main(){
	vuln();
}
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Cyber-Apocalypse-2023/Pwn/Questionnaire)-[2023.03.19|13:08:02(HKT)] └> nc {target_ip} 32022 This is a simple questionnaire to get started with the basics. ◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉ ◉ ◉ ◉ When compiling C/C++ source code in Linux, an ELF (Executable and Linkable Format) file is created. ◉ ◉ The flags added when compiling can affect the binary in various ways, like the protections. ◉ ◉ Another th

## Placeholders to review

`HKT`, `LSB`, `SYSV`, `GNU`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
