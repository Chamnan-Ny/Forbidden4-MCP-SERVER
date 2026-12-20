# EKOPARTY PRE-CTF 2015: Login!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7AA5DA821C4B1A5E`
> Repository: ctfs/write-ups-2015
> Original path: ekoparty-pre-ctf-2015/pwn/login/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ekoparty-pre-ctf-2015/pwn/login/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Ekoparty Pre CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups:

## Concept

by polym This writeup is based on following writeups:

## Objective

Reproduce the documented solution for EKOPARTY PRE-CTF 2015: Login! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

netcat, python, gdb, file, radare2

## Phases

### analysis: Meta

Keywords: Stack Overflow Check Evasion Difficulty: beginner We are given a zip that contains a x86-64bit non-stripped ELF for Linux: We have to provide a flag file to run it locally: echo '<REDACTED_FLAG>' > flag.txt. Running it: We can provide a username and password as input. Decompiling the binary with radare2: The binary does the following: Read content of flag.txt using fopen and fgets into the stack at rbp-0xa0. Store size of username string 0x11 and size of password string

```bash
7z x pwn50.zip -oout

7-Zip [64] 9.20  Copyright (c) 1999-2010 Igor Pavlov  2010-11-18
p7zip Version 9.20 (locale=en_US.UTF-8,Utf16=on,HugeFiles=on,1 CPU)

Processing archive: pwn50.zip

Extracting  flag

Everything is Ok

Size:       8971
Compressed: 2970
cd out
file flag
flag: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=36d90477a8214ae522b46125cf8296e52a3a2d6c, not stripped
```

**Expected:** $ python2.7 solve.py
[+] Started program './flag'
User : 
Password : 
[+] Recieving all data: Done (62B)
[*] Program './flag' stopped with exit code 0
Welcome guest!
Your flag is : <REDACTED_FLAG>

### analysis: Meta (command 2)

Keywords: Stack Overflow Check Evasion Difficulty: beginner We are given a zip that contains a x86-64bit non-stripped ELF for Linux: We have to provide a flag file to run it locally: echo '<REDACTED_FLAG>' > flag.txt. Running it: We can provide a username and password as input. Decompiling the binary with radare2: The binary does the following: Read content of flag.txt using fopen and fgets into the stack at rbp-0xa0. Store size of username string 0x11 and size of password string

```bash
./flag
User : username
Password : <REDACTED_SECRET>
```

**Expected:** $ python2.7 solve.py
[+] Started program './flag'
User : 
Password : 
[+] Recieving all data: Done (62B)
[*] Program './flag' stopped with exit code 0
Welcome guest!
Your flag is : <REDACTED_FLAG>

### analysis: Meta (command 3)

Keywords: Stack Overflow Check Evasion Difficulty: beginner We are given a zip that contains a x86-64bit non-stripped ELF for Linux: We have to provide a flag file to run it locally: echo '<REDACTED_FLAG>' > flag.txt. Running it: We can provide a username and password as input. Decompiling the binary with radare2: The binary does the following: Read content of flag.txt using fopen and fgets into the stack at rbp-0xa0. Store size of username string 0x11 and size of password string

```bash
./flag
User : charly
Password : <REDACTED_SECRET>
Welcome guest!
```

**Expected:** $ python2.7 solve.py
[+] Started program './flag'
User : 
Password : 
[+] Recieving all data: Done (62B)
[*] Program './flag' stopped with exit code 0
Welcome guest!
Your flag is : <REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `ekoparty-pre-ctf-2015/pwn/login/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/ekoparty-pre-ctf-2015/pwn/login/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
