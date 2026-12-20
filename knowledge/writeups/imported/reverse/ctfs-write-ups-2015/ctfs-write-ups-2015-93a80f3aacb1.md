# Hackover CTF 2015: easy-math

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9B817299D4D90596`
> Repository: ctfs/write-ups-2015
> Original path: hackover-ctf-2015/reversing/easy-math/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hackover-ctf-2015/reversing/easy-math/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Hackover CTF 2015
**Difficulty:** 

## Description

by polym Keywords: 32bit Linux Executable Simple Stack Smashing This writeup is based on following writeups: We are given a gzipped tar archive, which we extract using tar to get a 32bit Linux Executable for Intel 80386: Running the binary: As we can see, the bianry requests user input that is at maximum 10 (0xa) Bytes of size (including newline). Opening the binary in radare2, we can display the main function as a CFG: Another Visual Mode of radare2 is very helpful in this case, which quickly shows you calls to other functions and static strings: Down at the bottom, we can see a sym.shell call, which just executes /bin/sh: Now we know that our goal is to direct the control flow of our Execu

## Concept

by polym Keywords: 32bit Linux Executable Simple Stack Smashing This writeup is based on following writeups: We are given a gzipped tar archive, which we extract using tar to get a 32bit Linux Executable for Intel 80386: Running the binary: As we can see, the bianry requests user input that is at maximum 10 (0xa) Bytes of size (including newline). Opening the binary in radare2, we can display the main function as a CFG: Another Visual Mode of radare2 is very helpful in this case, which quickly shows you calls to other functions and static strings: Down at the bottom, we can see a sym.shell call, which just executes /bin/sh: Now we know that our goal is to direct the control flow of our Execu

## Objective

Reproduce the documented solution for Hackover CTF 2015: easy-math and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, socat, python, gdb, strings, file, radare2

## Phases

### analysis: Write-up

by polym Keywords: 32bit Linux Executable Simple Stack Smashing This writeup is based on following writeups: We are given a gzipped tar archive, which we extract using tar to get a 32bit Linux Executable for Intel 80386: Running the binary: As we can see, the bianry requests user input that is at maximum 10 (0xa) Bytes of size (including newline). Opening the binary in radare2, we can display the main function as a CFG: Another Visual Mode of radare2 is very helpful in this case, which quickly s

```bash
tar xvf easy_math-3389b83370c30874e25f2f7029938f07.tgz
easy_math
file easy_math
easy_math: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=ee2dccecb81b8d0e4e2efbe46606f867138ad73f, not stripped
```

**Expected:** $ p solve.py 
[+] Opening connection to localhost on port 6666: Done
Warmup: sh0w m3 h0w 1337 y0u 4r3> 
[*] Switching to interactive mode
$ ls
easy_math
flag.txt
$ cat flag.txt
<REDACTED_FLAG>

### analysis: Write-up (command 2)

by polym Keywords: 32bit Linux Executable Simple Stack Smashing This writeup is based on following writeups: We are given a gzipped tar archive, which we extract using tar to get a 32bit Linux Executable for Intel 80386: Running the binary: As we can see, the bianry requests user input that is at maximum 10 (0xa) Bytes of size (including newline). Opening the binary in radare2, we can display the main function as a CFG: Another Visual Mode of radare2 is very helpful in this case, which quickly s

```bash
./easy_math
Warmup: sh0w m3 h0w 1337 y0u 4r3> 0123456789abcdef
abcdef
No command 'abcdef' found, did you mean:
 Command 'abcde' from package 'abcde' (universe)
abcdef: command not found
```

**Expected:** $ p solve.py 
[+] Opening connection to localhost on port 6666: Done
Warmup: sh0w m3 h0w 1337 y0u 4r3> 
[*] Switching to interactive mode
$ ls
easy_math
flag.txt
$ cat flag.txt
<REDACTED_FLAG>

### analysis: Write-up (command 3)

by polym Keywords: 32bit Linux Executable Simple Stack Smashing This writeup is based on following writeups: We are given a gzipped tar archive, which we extract using tar to get a 32bit Linux Executable for Intel 80386: Running the binary: As we can see, the bianry requests user input that is at maximum 10 (0xa) Bytes of size (including newline). Opening the binary in radare2, we can display the main function as a CFG: Another Visual Mode of radare2 is very helpful in this case, which quickly s

```bash
----------------------
ebp-0x14 |  |  |  |  |
ebp-0x10 |CA|4D|AB|E8|
ebp-0x0c |0B|B0|37|13|
ebp-0x08 |  |  |  |  |
ebp-0x04 |  |  |  |  |
ebp-0x00 |  |  |  |  |
----------------------
```

**Expected:** $ p solve.py 
[+] Opening connection to localhost on port 6666: Done
Warmup: sh0w m3 h0w 1337 y0u 4r3> 
[*] Switching to interactive mode
$ ls
easy_math
flag.txt
$ cat flag.txt
<REDACTED_FLAG>

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `hackover-ctf-2015/reversing/easy-math/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/hackover-ctf-2015/reversing/easy-math/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
