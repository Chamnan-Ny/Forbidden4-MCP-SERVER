---
id: challenge-gatekeep-2fe279
name: gatekeep
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆ 529 solves / 138 points
category: pwn
triggers: [gatekeep, buffer_overflow, la ctf 2023]
tools: [netcat, python, checksec, file]
artifacts: [.so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-7820b92b9423
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# gatekeep

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-7820b92b9423.json` (`TECH-875B1155AB1DC1C3`)
**Source validation:** `imported`

## When to use

- gatekeep
- buffer_overflow
- LA CTF 2023

## Steps

### 1. Find the flag

In this challenge, we can download 3 files: Dockerfile gatekeep gatekeep.c Let's try to run the 64-bit executable: So we need to provide a correct password. checksec: As you can see, NX and PIE are enabled, which means we can't inject shellcodes and every time we run the file it gets loaded into a different memory address. Let's break the gatekeep.c C source code down! In line 60 - 65, the main() function will call a function called check(): Function check(): In here, we see that the correct pas

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Pwn/gatekeep)-[2023.02.11|15:48:00(HKT)]
└> file *
Dockerfile: ASCII text
gatekeep:   ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=80c46fdc485592ada59a02cc96b63fc03e9c6434, for GNU/Linux 3.2.0, not stripped
gatekeep.c: C source, ASCII text
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Pwn/gatekeep)-[2023.02.11|15:50:07(HKT)] └> checksec gatekeep [!] Could not populate PLT: invalid syntax (unicorn.py, line 110) [*] '/home/siunam/ctf/LA-CTF-2023/Pwn/gatekeep/gatekeep' Arch: amd64-64-little RELRO: Partial RELRO Stack: No canary found NX: NX enabled PIE: PIE enabled ... ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/my-chemical-romance)-[2023.02.11|15:57:42(HKT)] └> python3 -c "print('A'*1337)" AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

### 2. Find the flag (command 2)

In this challenge, we can download 3 files: Dockerfile gatekeep gatekeep.c Let's try to run the 64-bit executable: So we need to provide a correct password. checksec: As you can see, NX and PIE are enabled, which means we can't inject shellcodes and every time we run the file it gets loaded into a different memory address. Let's break the gatekeep.c C source code down! In line 60 - 65, the main() function will call a function called check(): Function check(): In here, we see that the correct pas

```bash
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Pwn/gatekeep)-[2023.02.11|15:49:19(HKT)]
└> chmod +x gatekeep
┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Pwn/gatekeep)-[2023.02.11|15:49:51(HKT)]
└> ./gatekeep
If I gaslight you enough, you won't be able to guess my password! :)
Password:
abc
I swore that was the right password ...
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Pwn/gatekeep)-[2023.02.11|15:50:07(HKT)] └> checksec gatekeep [!] Could not populate PLT: invalid syntax (unicorn.py, line 110) [*] '/home/siunam/ctf/LA-CTF-2023/Pwn/gatekeep/gatekeep' Arch: amd64-64-little RELRO: Partial RELRO Stack: No canary found NX: NX enabled PIE: PIE enabled ... ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/my-chemical-romance)-[2023.02.11|15:57:42(HKT)] └> python3 -c "print('A'*1337)" AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

### 3. Find the flag (command 3)

In this challenge, we can download 3 files: Dockerfile gatekeep gatekeep.c Let's try to run the 64-bit executable: So we need to provide a correct password. checksec: As you can see, NX and PIE are enabled, which means we can't inject shellcodes and every time we run the file it gets loaded into a different memory address. Let's break the gatekeep.c C source code down! In line 60 - 65, the main() function will call a function called check(): Function check(): In here, we see that the correct pas

```bash
int main(){
    setbuf(stdout, NULL);
    printf("If I gaslight you enough, you won't be able to guess my password! :)\n");
    check();
    return 0;
}
```

**Expected:** ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Pwn/gatekeep)-[2023.02.11|15:50:07(HKT)] └> checksec gatekeep [!] Could not populate PLT: invalid syntax (unicorn.py, line 110) [*] '/home/siunam/ctf/LA-CTF-2023/Pwn/gatekeep/gatekeep' Arch: amd64-64-little RELRO: Partial RELRO Stack: No canary found NX: NX enabled PIE: PIE enabled ... ┌[siunam♥earth]-(~/ctf/LA-CTF-2023/Web/my-chemical-romance)-[2023.02.11|15:57:42(HKT)] └> python3 -c "print('A'*1337)" AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

## Placeholders to review

`HKT`, `LSB`, `SYSV`, `GNU`, `NULL`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
