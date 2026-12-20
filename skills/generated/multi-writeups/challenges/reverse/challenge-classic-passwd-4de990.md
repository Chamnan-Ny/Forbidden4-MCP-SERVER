---
id: challenge-classic-passwd-4de990
name: Classic Passwd
description: After downloading the binary, I ran a few checks: Probably time for some r2.
category: reverse
triggers: [classic passwd, dynamic_analysis, unknown, classic, passwd]
tools: [strings, file, binwalk, radare2, ltrace]
artifacts: [.so]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-tryhackme-writeups-9386c2557cb3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Classic Passwd

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-tryhackme-writeups-9386c2557cb3.json` (`TECH-78150C9A68BDA1E7`)
**Source validation:** `imported`

## When to use

- Classic Passwd
- dynamic_analysis
- Unknown

## Steps

### 1. Starting off

After downloading the binary, I ran a few checks: Probably time for some r2.

```bash
root@kali:~/CTFs/TryHackMe/classicpassword# file Challenge.Challenge
Challenge.Challenge: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=b80ce38cb25d043128bc2c4e1e122c3d4fbba7f7, for GNU/Linux 3.2.0, not stripped
```

**Expected:** root@kali:~/CTFs/TryHackMe/classicpassword# strings Challenge.Challenge /lib64/ld-linux-x86-64.so.2 strcpy exit __isoc99_scanf puts printf __cxa_finalize strcmp __libc_start_main libc.so.6 GLIBC_2.7 GLIBC_2.2.5 _ITM_deregisterTMCloneTable __gmon_start__ _ITM_registerTMCloneTable u/UH Made by H 4non https://H github.cH om/n0obiH AGB6js5dH 9dkGf []A\A]A^A_ Insert your username: Welcome Authentication Error <REDACTED_FLAG> <-- FANCY THAT! ;*3$" GCC: (Debian 10.2.0-16) 10.2.0 crtstuff.c deregister_t

### 2. Starting off (command 2)

After downloading the binary, I ran a few checks: Probably time for some r2.

```bash
root@kali:~/CTFs/TryHackMe/classicpassword# binwalk Challenge.Challenge

DECIMAL       HEXADECIMAL     DESCRIPTION
--------------------------------------------------------------------------------
0             0x0             ELF, 64-bit LSB shared object, AMD x86-64, version 1 (SYSV)
```

**Expected:** root@kali:~/CTFs/TryHackMe/classicpassword# strings Challenge.Challenge /lib64/ld-linux-x86-64.so.2 strcpy exit __isoc99_scanf puts printf __cxa_finalize strcmp __libc_start_main libc.so.6 GLIBC_2.7 GLIBC_2.2.5 _ITM_deregisterTMCloneTable __gmon_start__ _ITM_registerTMCloneTable u/UH Made by H 4non https://H github.cH om/n0obiH AGB6js5dH 9dkGf []A\A]A^A_ Insert your username: Welcome Authentication Error <REDACTED_FLAG> <-- FANCY THAT! ;*3$" GCC: (Debian 10.2.0-16) 10.2.0 crtstuff.c deregister_t

### 3. Starting off (command 3)

After downloading the binary, I ran a few checks: Probably time for some r2.

```bash
root@kali:~/CTFs/TryHackMe/classicpassword# ./Challenge.Challenge
Insert your username:
```

**Expected:** root@kali:~/CTFs/TryHackMe/classicpassword# strings Challenge.Challenge /lib64/ld-linux-x86-64.so.2 strcpy exit __isoc99_scanf puts printf __cxa_finalize strcmp __libc_start_main libc.so.6 GLIBC_2.7 GLIBC_2.2.5 _ITM_deregisterTMCloneTable __gmon_start__ _ITM_registerTMCloneTable u/UH Made by H 4non https://H github.cH om/n0obiH AGB6js5dH 9dkGf []A\A]A^A_ Insert your username: Welcome Authentication Error <REDACTED_FLAG> <-- FANCY THAT! ;*3$" GCC: (Debian 10.2.0-16) 10.2.0 crtstuff.c deregister_t

### 4. r2

r2 is a reverse engineering command line tool. Start it like so: radare2 -d Challenge.Challenge Next step is to aa which means analyse all. Give it a minute, and then do as follows: We can see two interesting functions. sym.vuln and sym.gfl. We can analyse them the same way pdf @sym.vuln and pdf @sym.gfl. Lets do that!

```bash
│           ; var int64_t var_2c0h @ rbp-0x2c0
│           ; var int64_t var_23eh @ rbp-0x23e
│           ; var int64_t var_236h @ rbp-0x236
│           ; var int64_t var_232h @ rbp-0x232
│           ; var int64_t var_230h @ rbp-0x230
│           ; var int64_t var_30h @ rbp-0x30
│           ; var int64_t var_28h @ rbp-0x28
│           ; var int64_t var_20h @ rbp-0x20
│           ; var int64_t var_18h @ rbp-0x18
│           ; var int64_t var_16h @ rbp-0x16
│           ; var int64_t var_dh @ rbp-0xd
│           ; var int64_t var_5h @ rbp-0x5
│           ; var int64_t var_1h @ rbp-0x1
```

**Expected:** [0x7f7b77356090]> pdf @main ; DATA XREF from entry0 @ 0x564a4392e0bd ┌ 31: int main (int argc, char **argv, char **envp); │ 0x564a4392e2f6 55 push rbp │ 0x564a4392e2f7 4889e5 mov rbp, rsp │ 0x564a4392e2fa b800000000 mov eax, 0 │ 0x564a4392e2ff e881feffff call sym.vuln │ 0x564a4392e304 b800000000 mov eax, 0 │ 0x564a4392e309 e87bffffff call sym.gfl │ 0x564a4392e30e b800000000 mov eax, 0 │ 0x564a4392e313 5d pop rbp └ 0x564a4392e314 c3 ret [0x7f7b77356090]> ... [0x7f7b77356090]> pdf @sym.gfl ; CALL 

### 5. r2 (command 2)

r2 is a reverse engineering command line tool. Start it like so: radare2 -d Challenge.Challenge Next step is to aa which means analyse all. Give it a minute, and then do as follows: We can see two interesting functions. sym.vuln and sym.gfl. We can analyse them the same way pdf @sym.vuln and pdf @sym.gfl. Lets do that!

```bash
│           0x564a4392e185      55             push rbp
│           0x564a4392e186      4889e5         mov rbp, rsp
│           0x564a4392e189      4881ecc00200.  sub rsp, 0x2c0
│           0x564a4392e190      48b84d616465.  movabs rax, 0x207962206564614d ; 'Made by '
│           0x564a4392e19a      488945f3       mov qword [var_dh], rax
│           0x564a4392e19e      c745fb346e6f.  mov dword [var_5h], 0x6e6f6e34 ; '4non'
│           0x564a4392e1a5      c645ff00       mov byte [var_1h], 0
│           0x564a4392e1a9      48b868747470.  movabs rax, 0x2f2f3a7370747468 ; 'https://'
│           0x564a4392e1b3      48ba67697468.  movabs rdx, 0x632e627568746967 ; 'github.c'
│           0x564a4392e1bd      488945d0       mov qword [var_30h], rax
│           0x564a4392e1c1      488955d8       mov qword [var_28h], rdx
│           0x564a4392e1c5      48b86f6d2f6e.  movabs rax, 0x69626f306e2f6d6f ; 'om/n0obi'
│           0x564a4392e1cf      488945e0       mov qword [var_20h], rax
│           0x564a4392e1d3      66c745e87434   mov word [var_18h], 0x3474 ; 't4'
```

**Expected:** [0x7f7b77356090]> pdf @main ; DATA XREF from entry0 @ 0x564a4392e0bd ┌ 31: int main (int argc, char **argv, char **envp); │ 0x564a4392e2f6 55 push rbp │ 0x564a4392e2f7 4889e5 mov rbp, rsp │ 0x564a4392e2fa b800000000 mov eax, 0 │ 0x564a4392e2ff e881feffff call sym.vuln │ 0x564a4392e304 b800000000 mov eax, 0 │ 0x564a4392e309 e87bffffff call sym.gfl │ 0x564a4392e30e b800000000 mov eax, 0 │ 0x564a4392e313 5d pop rbp └ 0x564a4392e314 c3 ret [0x7f7b77356090]> ... [0x7f7b77356090]> pdf @sym.gfl ; CALL 

### 6. r2 (command 3)

r2 is a reverse engineering command line tool. Start it like so: radare2 -d Challenge.Challenge Next step is to aa which means analyse all. Give it a minute, and then do as follows: We can see two interesting functions. sym.vuln and sym.gfl. We can analyse them the same way pdf @sym.vuln and pdf @sym.gfl. Lets do that!

```bash
│           0x564a4392e1dd      48b841474236.  movabs rax, 0x6435736a36424741 ; 'AGB6js5d'
│           0x564a4392e1e7      488985c2fdff.  mov qword [var_23eh], rax
│           0x564a4392e1ee      c785cafdffff.  mov dword [var_236h], 0x476b6439 ; '9dkG'
│           0x564a4392e1f8      66c785cefdff.  mov word [var_232h], 0x37 ; '7' ; 55
│           0x564a4392e201      488d3dfc0d00.  lea rdi, str.Insert_your_username:_ ; 0x564a4392f004 ; "Insert your username: "
│           0x564a4392e208      b800000000     mov eax, 0
│           0x564a4392e20d      e83efeffff     call sym.imp.printf     ; int printf(const char *format)
```

**Expected:** [0x7f7b77356090]> pdf @main ; DATA XREF from entry0 @ 0x564a4392e0bd ┌ 31: int main (int argc, char **argv, char **envp); │ 0x564a4392e2f6 55 push rbp │ 0x564a4392e2f7 4889e5 mov rbp, rsp │ 0x564a4392e2fa b800000000 mov eax, 0 │ 0x564a4392e2ff e881feffff call sym.vuln │ 0x564a4392e304 b800000000 mov eax, 0 │ 0x564a4392e309 e87bffffff call sym.gfl │ 0x564a4392e30e b800000000 mov eax, 0 │ 0x564a4392e313 5d pop rbp └ 0x564a4392e314 c3 ret [0x7f7b77356090]> ... [0x7f7b77356090]> pdf @sym.gfl ; CALL 

### 7. Different method

The other way to solve this would be to run ltrace: Documented artifact: root@kali:~/CTFs/TryHackMe/classicpassword# ltrace ./Challenge.Challenge printf("Insert your username: ") = 22 __isoc99_scanf(0x558b2944d01b, 0x7ffc0749c890, 0, 0Insert your username: aweawie ) = 1 strcpy(0x7ffc0749c800, "aweawie") = 0x7ffc0749c800 strcmp("aweawie", "**********") = 32 puts("\nAuthentication Error" Authentication Error ) = 22 exit(0 +++ exited (status 0) +++

## Placeholders to review

`LSB`, `SYSV`, `GNU`, `DECIMAL`, `HEXADECIMAL`, `DESCRIPTION`, `AMD`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
