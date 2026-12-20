# Vancouver BSides CTF 2015: Sushi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-195C993CAAA1EFAD`
> Repository: ctfs/write-ups-2015
> Original path: bsides-vancouver-ctf-2015/ownable/sushi/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/bsides-vancouver-ctf-2015/ownable/sushi/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Bsides Vancouver CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: (down) (cached) or or

## Concept

by polym This writeup is based on following writeups: (down) (cached) or or

## Objective

Reproduce the documented solution for Vancouver BSides CTF 2015: Sushi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

python, gdb, checksec, file, radare2

## Phases

### analysis: Meta

Keywords: Stack Overflow in gets We are given a stripped x86-64 bit for Linux: Running it: checksec tells us that no security is enabled: Since NX is disabled, we might be able to push shellcode to the stack using a stack overflow and execute it. However, we might have to deal with ASLR. Decompiling the binary's main using radare2: Since the binary is stripped, we don't see any other functions that might be of interest: Having the 64-bit C calling convention order in mind, the code becomes prett

```bash
file sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8
sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=ecf8d3deb9274a9ce4ab4532469a1f3027534d92, stripped
```

**Expected:** [0x004004a0]> aa
[0x004004a0]> afl | sort -k1 | column -t
0x00400450  16  2  sym.imp.printf
0x00400460  16  2  sym.imp.__libc_start_main
0x00400480  16  2  sym.imp.gets
0x00400490  16  2  sym.imp.fflush
0x004004a0  42  1  entry0
0x00400596  93  1  main
...
$ p solve.py 
[+] Started program './sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8'
[*] Switching to interactive mode
Sorry, $0.49 is not enough.
$ cat flag.txt
<REDACTED_FLAG>
[*] Stopped program './sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8'

### analysis: Meta (command 2)

Keywords: Stack Overflow in gets We are given a stripped x86-64 bit for Linux: Running it: checksec tells us that no security is enabled: Since NX is disabled, we might be able to push shellcode to the stack using a stack overflow and execute it. However, we might have to deal with ASLR. Decompiling the binary's main using radare2: Since the binary is stripped, we don't see any other functions that might be of interest: Having the 64-bit C calling convention order in mind, the code becomes prett

```bash
./sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8
Deposit money for sushi here: 0x7fff53177780
100
Sorry, $0.49 is not enough.
```

**Expected:** [0x004004a0]> aa
[0x004004a0]> afl | sort -k1 | column -t
0x00400450  16  2  sym.imp.printf
0x00400460  16  2  sym.imp.__libc_start_main
0x00400480  16  2  sym.imp.gets
0x00400490  16  2  sym.imp.fflush
0x004004a0  42  1  entry0
0x00400596  93  1  main
...
$ p solve.py 
[+] Started program './sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8'
[*] Switching to interactive mode
Sorry, $0.49 is not enough.
$ cat flag.txt
<REDACTED_FLAG>
[*] Stopped program './sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8'

### analysis: Meta (command 3)

Keywords: Stack Overflow in gets We are given a stripped x86-64 bit for Linux: Running it: checksec tells us that no security is enabled: Since NX is disabled, we might be able to push shellcode to the stack using a stack overflow and execute it. However, we might have to deal with ASLR. Decompiling the binary's main using radare2: Since the binary is stripped, we don't see any other functions that might be of interest: Having the 64-bit C calling convention order in mind, the code becomes prett

```bash
gdb-peda$ checksec
CANARY    : disabled
FORTIFY   : disabled
NX        : disabled
PIE       : disabled
RELRO     : disabled
```

**Expected:** [0x004004a0]> aa
[0x004004a0]> afl | sort -k1 | column -t
0x00400450  16  2  sym.imp.printf
0x00400460  16  2  sym.imp.__libc_start_main
0x00400480  16  2  sym.imp.gets
0x00400490  16  2  sym.imp.fflush
0x004004a0  42  1  entry0
0x00400596  93  1  main
...
$ p solve.py 
[+] Started program './sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8'
[*] Switching to interactive mode
Sorry, $0.49 is not enough.
$ cat flag.txt
<REDACTED_FLAG>
[*] Stopped program './sushi-a6cbcb6858835fbc6d0b397d50541198cb4f98c8'

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `bsides-vancouver-ctf-2015/ownable/sushi/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/bsides-vancouver-ctf-2015/ownable/sushi/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
