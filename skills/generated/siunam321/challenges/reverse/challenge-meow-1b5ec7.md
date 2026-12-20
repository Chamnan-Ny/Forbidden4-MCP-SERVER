---
id: challenge-meow-1b5ec7
name: Meow
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: reverse
triggers: [meow, dynamic_analysis, unknown]
tools: [strings, file, ltrace, strace]
artifacts: [.so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-7f47f2c70773
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Meow

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7f47f2c70773.json` (`TECH-935F5B84561971BE`)
**Source validation:** `imported`

## When to use

- Meow
- dynamic_analysis
- Unknown

## Steps

### 1. Enumeration

In this challenge, we can download a file: Which is a 64-bit ELF executable! We can try to run it: Nothing? Can we use strings to list all the strings? Nothing weird... How about ltrace? ltrace intercepts and records the dynamic library calls which are called by the executed process and the signals which are received by that process. It can also intercept and print the system calls executed by the program. Hmm... strace? strace intercepts and records the system calls which are called by a proces

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Rev/Meow)-[2023.02.17|20:38:40(HKT)]
└> file meow
meow: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=e5364dd913e17a0a897677ff1234cbd21547bdd8, for GNU/Linux 4.4.0, not stripped
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Rev/Meow)-[2023.02.17|20:38:41(HKT)]
└> chmod +x meow
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Rev/Meow)-[2023.02.17|20:43:29(HKT)] └> strings meow /lib64/ld-linux-x86-64.so.2 __libc_start_main __cxa_finalize libc.so.6 GLIBC_2.2.5 GLIBC_2.34 _ITM_deregisterTMCloneTable __gmon_start__ _ITM_registerTMCloneTable PTE1 u3UH GCC: (GNU) 12.2.1 20230201 _DYNAMIC __GNU_EH_FRAME_HDR _GLOBAL_OFFSET_TABLE_ __libc_start_main@GLIBC_2.34 _ITM_deregisterTMCloneTable _edata _fini __data_start __gmon_start__ __dso_handle _IO_stdin_used _end __bss_start main [...] ... ┌[

### 2. Enumeration (command 2)

In this challenge, we can download a file: Which is a 64-bit ELF executable! We can try to run it: Nothing? Can we use strings to list all the strings? Nothing weird... How about ltrace? ltrace intercepts and records the dynamic library calls which are called by the executed process and the signals which are received by that process. It can also intercept and print the system calls executed by the program. Hmm... strace? strace intercepts and records the system calls which are called by a proces

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Rev/Meow)-[2023.02.17|20:38:44(HKT)]
└> ./meow
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Rev/Meow)-[2023.02.17|20:43:29(HKT)] └> strings meow /lib64/ld-linux-x86-64.so.2 __libc_start_main __cxa_finalize libc.so.6 GLIBC_2.2.5 GLIBC_2.34 _ITM_deregisterTMCloneTable __gmon_start__ _ITM_registerTMCloneTable PTE1 u3UH GCC: (GNU) 12.2.1 20230201 _DYNAMIC __GNU_EH_FRAME_HDR _GLOBAL_OFFSET_TABLE_ __libc_start_main@GLIBC_2.34 _ITM_deregisterTMCloneTable _edata _fini __data_start __gmon_start__ __dso_handle _IO_stdin_used _end __bss_start main [...] ... ┌[

### 3. Enumeration (command 3)

In this challenge, we can download a file: Which is a 64-bit ELF executable! We can try to run it: Nothing? Can we use strings to list all the strings? Nothing weird... How about ltrace? ltrace intercepts and records the dynamic library calls which are called by the executed process and the signals which are received by that process. It can also intercept and print the system calls executed by the program. Hmm... strace? strace intercepts and records the system calls which are called by a proces

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/Rev/Meow)-[2023.02.17|20:43:57(HKT)]
└> ltrace ./meow
+++ exited (status 0) +++
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/Rev/Meow)-[2023.02.17|20:43:29(HKT)] └> strings meow /lib64/ld-linux-x86-64.so.2 __libc_start_main __cxa_finalize libc.so.6 GLIBC_2.2.5 GLIBC_2.34 _ITM_deregisterTMCloneTable __gmon_start__ _ITM_registerTMCloneTable PTE1 u3UH GCC: (GNU) 12.2.1 20230201 _DYNAMIC __GNU_EH_FRAME_HDR _GLOBAL_OFFSET_TABLE_ __libc_start_main@GLIBC_2.34 _ITM_deregisterTMCloneTable _edata _fini __data_start __gmon_start__ __dso_handle _IO_stdin_used _end __bss_start main [...] ... ┌[

## Placeholders to review

`HKT`, `LSB`, `SYSV`, `GNU`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
