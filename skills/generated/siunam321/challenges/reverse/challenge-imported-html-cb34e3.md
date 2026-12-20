---
id: challenge-imported-html-cb34e3
name: Imported HTML (dcd6f5)
description: Are you able to solve this challenge involving reverse engineering and exploit development? Difficulty: Easy Overall difficulty for me: Easy Initial foothold: Easy Privilege escalation: N/A
category: reverse
triggers: [imported html, decompilation, tryhackme, imported, html]
tools: [netcat, python, pwntools, gdb, checksec, file, wireshark, tcpdump]
artifacts: [.so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-223733c28fea
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-223733c28fea.json` (`TECH-09ADEF5574475786`)
**Source validation:** `imported`

## When to use

- Imported HTML
- decompilation
- TryHackMe

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output. Documented artifact: ┌──(root🌸siunam)-[~/ctf/thm/ctf/Dear_QA] └─# file DearQA.DearQA DearQA.DearQA: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.32, BuildID[sha1]=8dae71dcf7b3fe612fe9f7a4d0fa068ff3fc93bd, not stripped

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Dear_QA] └─# checksec DearQA.DearQA [*] '/root/ctf/thm/ctf/Dear_QA/DearQA.DearQA' Arch: amd64-64-little RELRO: No RELRO Stack: No canary found NX: NX disabled PIE: No PIE (0x400000) RWX: Has RWX segments

### 3. Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Dear_QA] └─# /opt/Cutter-v2.0.5-x64.Linux.AppImage DearQA.DearQA

### 4. Documented command 4

Run the documented command 4 and inspect its output.

```bash
#include

int32_t main (void) {
 const char * var_20h;
 puts ("Welcome dearQA");
 puts ("I am sysadmin, i am new in developing");
 eax = 0;
 printf ("What's your name: ");
 rax = *(stdout);
 rdi = *(stdout);
 fflush ();
 rax = &var_20h;
 rsi = rax;
 edi = 0x400851;
 eax = 0;
 isoc99_scanf ();
 rax = &var_20h;
 rsi = rax;
 eax = 0;
 printf ("Hello: %s\n");
 eax = 0;
 return rax;
}
```

### 5. Documented command 5

Run the documented command 5 and inspect its output.

```bash
#include

int64_t vuln (void) {
 puts ("Congratulations!");
 puts ("You have entered in the secret function!");
 rax = *(stdout);
 rdi = *(stdout);
 fflush ();
 edx = 0;
 esi = 0;
 edi = "/bin/bash";
 execve ();
 return rax;
}
```

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: ┌──(root🌸siunam)-[~/ctf/thm/ctf/Dear_QA] └─# ./DearQA.DearQA Welcome dearQA I am sysadmin, i am new in developing What's your name: AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA Hello: AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA zsh: segmentation fault ./DearQA.DearQA

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
