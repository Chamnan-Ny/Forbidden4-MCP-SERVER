---
id: challenge-imported-html-036061
name: Imported HTML
description: Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆
category: pwn
triggers: [imported html, buffer_overflow, unknown, imported, html]
tools: [netcat, python, gdb, checksec, file, wireshark]
artifacts: [.so]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-e8347dda1695
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Imported HTML

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-e8347dda1695.json` (`TECH-12B0E5BEB5245E1F`)
**Source validation:** `imported`

## When to use

- Imported HTML
- buffer_overflow
- Unknown

## Steps

### 1. Enumeration

In this challenge, we can download a file: It's an ELF 32-bit executable! checksec: As you can see, it has no memory protection at all. Let's try to run it: In here, the executable will ask us for input. Then, we can use gdb to disassemble the binary: (I'm using gef plugin) First, we want to know what the main() function is doing: In 0x0804927d , it calls a function called puts(), which should prints out "can you pass me?". Then, in 0x0804928c , it calls a function called gets(), which is gettin

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:37:24(HKT)]
└> file babyFlow
babyFlow: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux.so.2, BuildID[sha1]=e5fdcc6030ccf9d36747c71494f2c13507cf5a5a, for GNU/Linux 4.4.0, not stripped
┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:38:15(HKT)]
└> chmod +x babyFlow
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:38:42(HKT)] └> checksec babyFlow [!] Could not populate PLT: invalid syntax (unicorn.py, line 110) [*] '/home/siunam/ctf/Incognito-4.0/pwn/babyFlow/babyFlow' Arch: i386-32-little RELRO: Partial RELRO Stack: No canary found NX: NX disabled PIE: No PIE (0x8048000) RWX: Has RWX segments ... ┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:38:44(HKT)] └> gdb babyFlow [...] gef➤

### 2. Enumeration (command 2)

In this challenge, we can download a file: It's an ELF 32-bit executable! checksec: As you can see, it has no memory protection at all. Let's try to run it: In here, the executable will ask us for input. Then, we can use gdb to disassemble the binary: (I'm using gef plugin) First, we want to know what the main() function is doing: In 0x0804927d , it calls a function called puts(), which should prints out "can you pass me?". Then, in 0x0804928c , it calls a function called gets(), which is gettin

```bash
┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:42:40(HKT)]
└> ./babyFlow
can you pass me?
hello
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:38:42(HKT)] └> checksec babyFlow [!] Could not populate PLT: invalid syntax (unicorn.py, line 110) [*] '/home/siunam/ctf/Incognito-4.0/pwn/babyFlow/babyFlow' Arch: i386-32-little RELRO: Partial RELRO Stack: No canary found NX: NX disabled PIE: No PIE (0x8048000) RWX: Has RWX segments ... ┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:38:44(HKT)] └> gdb babyFlow [...] gef➤

### 3. Enumeration (command 3)

In this challenge, we can download a file: It's an ELF 32-bit executable! checksec: As you can see, it has no memory protection at all. Let's try to run it: In here, the executable will ask us for input. Then, we can use gdb to disassemble the binary: (I'm using gef plugin) First, we want to know what the main() function is doing: In 0x0804927d , it calls a function called puts(), which should prints out "can you pass me?". Then, in 0x0804928c , it calls a function called gets(), which is gettin

```bash
gef➤ disassemble main
Dump of assembler code for function main:
 0x08049256 : lea ecx,[esp+0x4]
 0x0804925a : and esp,0xfffffff0
 0x0804925d : push DWORD PTR [ecx-0x4]
 0x08049260 : push ebp
 0x08049261 : mov ebp,esp
 0x08049263 : push ebx
 0x08049264 : push ecx
 0x08049265 : sub esp,0x50
 0x08049268 : call 0x80490f0 
 0x0804926d : add ebx,0x2d87
 0x08049273 : sub esp,0xc
 0x08049276 : lea eax,[ebx-0x1fe4]
 0x0804927c : push eax
 0x0804927d : call 0x8049070

0x08049282 : add esp,0x10
 0x08049285 : sub esp,0xc
 0x08049288 : lea eax,[ebp-0x58]
 0x0804928b : push eax
 0x0804928c : call 0x8049050

0x08049291 : add esp,0x10
 0x08049294 : sub esp,0xc
 0x08049297 : lea eax,[ebp-0x58]
 0x0804929a : push eax
 0x0804929b : call 0x804922b

0x080492a0 : add esp,0x10
 0x080492a3 : mov eax,0x0
 0x080492a8 : lea esp,[ebp-0x8]
 0x080492ab : pop ecx
 0x080492ac : pop ebx
 0x080492ad : pop ebp
 0x080492ae : lea esp,[ecx-0x4]
 0x080492b1 : ret
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:38:42(HKT)] └> checksec babyFlow [!] Could not populate PLT: invalid syntax (unicorn.py, line 110) [*] '/home/siunam/ctf/Incognito-4.0/pwn/babyFlow/babyFlow' Arch: i386-32-little RELRO: Partial RELRO Stack: No canary found NX: NX disabled PIE: No PIE (0x8048000) RWX: Has RWX segments ... ┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|14:38:44(HKT)] └> gdb babyFlow [...] gef➤

### 4. Exploitation

Armed with above information, we can try to overflow the EIP register, so that we can execute /bin/sh! In gdb, we can set a breakpoint. Let's set it in *main+54, which is the gets() function is being called: Then, we can run the executable:

```bash
gef➤ break *main+54
Breakpoint 1 at 0x804928c
```

**Expected:** ┌[siunam♥earth]-(~/ctf/Incognito-4.0/pwn/babyFlow)-[2023.02.18|15:09:26(HKT)] └> python3 -c "print('A'*20)" AAAAAAAAAAAAAAAAAAAA ... gef➤ r [...] can you pass me? [...] gef➤ n Single stepping until exit from function main, which has no line number information. AAAAAAAAAAAAAAAAAAAA Program received signal SIGILL, Illegal instruction. 0xffffcf3e in ?? () [...] ──────────────────────────────────────────────────────────────────────────────────────────── registers ──── $eax : 0x0 $ebx : 0x804926d → a

## Placeholders to review

`HKT`, `LSB`, `SYSV`, `GNU`, `DWORD`, `PTR`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
