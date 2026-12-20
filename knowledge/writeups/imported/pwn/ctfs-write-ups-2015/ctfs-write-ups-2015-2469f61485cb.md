# backdoor CTF 2015: FORGOT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-898B432B26B3C1C2`
> Repository: ctfs/write-ups-2015
> Original path: backdoor-ctf-2015/exploit/forgot/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/exploit/forgot/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Backdoor CTF 2015
**Difficulty:** 

## Description

Category: Exploit Points: 200 Author: Abhishek Kandoi Difficulty: Solves: 76 Description: Fawkes has been playing around with Finite State Automaton lately. While exploring the concept of implementing regular expressions using FSA he thought of implementing an email-address validator. Recently, Lua started to annoy Fawkes. To this, Fawkes, challenged Lua to a battle of wits. Fawkes promised to reward Lua, only if she manages to transition to a non-reachable state in the FSA he implemented. The replication can be accessed here. Service running at hack.bckdr.in:8009

## Concept

Category: Exploit Points: 200 Author: Abhishek Kandoi Difficulty: Solves: 76 Description: Fawkes has been playing around with Finite State Automaton lately. While exploring the concept of implementing regular expressions using FSA he thought of implementing an email-address validator. Recently, Lua started to annoy Fawkes. To this, Fawkes, challenged Lua to a battle of wits. Fawkes promised to reward Lua, only if she manages to transition to a non-reachable state in the FSA he implemented. The replication can be accessed here. Service running at hack.bckdr.in:8009

## Objective

Reproduce the documented solution for backdoor CTF 2015: FORGOT and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, gdb, checksec, strings, file, radare2

## Phases

### analysis: Write-up

by polym This writeup is based on following writeups: To reproduce the writeup and test it locally, the binary provided needs a file named flag in the same directory containing the flag: We extract a binary from the gzipped compressed tar archive using tar xvf forgot-<REDACTED_HASH>.tar.gz. Using file, we see that we are dealing with an i386 32 bit stripped ELF: Using gdb-peda or checksec, we find out what kind of security is enabled: NX enabled - so we can't execute shellcode o

```bash
echo "<REDACTED_FLAG>" > flag
cat flag
<REDACTED_FLAG>
```

**Expected:** Reading symbols from ./forgot...(no debugging symbols found)...done.
gdb-peda$ r
Starting program: /home/vbox/pwn/tasks/backdoor-forgot/public/FORGOT/forgot 
What is your name?
> AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

Hi AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

                        Finite-State Automaton

I have implemented a robust FSA to validate email addresses
Throw a string at me and I will let you know if it is a valid email address

                                Cheers!

I should give you a pointer perhaps. Here: 8048654

Enter the string to be validate
> 
Program received signal SIGSEGV, Segmentation fault.
[----------------------------------registers-----------------------------------]
EAX: 0x41414141 ('AAAA')
EBX: 0x45 ('E')
ECX: 0x20 (' ')
EDX: 0x5 
ESI: 0x0 
EDI: 0x0 
EBP: 0xffffd558 --> 0x0 
ESP: 0xffffd4cc --> 0x8048a67 (mov    eax,ds:0x804b060)
EIP: 0x41414141 ('AAAA')
EFLAGS: 0x10246 (carry PARITY adjust ZERO s
...
[0x080484e0]> pdf @0x080488d4
/ (fcn) fcn.080488cf 426
| --------> 0x080488cf    837c247809   cmp dword [esp+0x78], 0x9
|- fcn.08048a40 421
|       ,=< 0x080488d4    0f8761010000 ja 0x8048a3b
|

### analysis: Write-up (command 2)

by polym This writeup is based on following writeups: To reproduce the writeup and test it locally, the binary provided needs a file named flag in the same directory containing the flag: We extract a binary from the gzipped compressed tar archive using tar xvf forgot-<REDACTED_HASH>.tar.gz. Using file, we see that we are dealing with an i386 32 bit stripped ELF: Using gdb-peda or checksec, we find out what kind of security is enabled: NX enabled - so we can't execute shellcode o

```bash
file forgot
forgot: ELF 32-bit LSB  executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=35930a2d9b048236694e9611073b759e1c88b8c4, stripped
```

**Expected:** Reading symbols from ./forgot...(no debugging symbols found)...done.
gdb-peda$ r
Starting program: /home/vbox/pwn/tasks/backdoor-forgot/public/FORGOT/forgot 
What is your name?
> AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

Hi AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

                        Finite-State Automaton

I have implemented a robust FSA to validate email addresses
Throw a string at me and I will let you know if it is a valid email address

                                Cheers!

I should give you a pointer perhaps. Here: 8048654

Enter the string to be validate
> 
Program received signal SIGSEGV, Segmentation fault.
[----------------------------------registers-----------------------------------]
EAX: 0x41414141 ('AAAA')
EBX: 0x45 ('E')
ECX: 0x20 (' ')
EDX: 0x5 
ESI: 0x0 
EDI: 0x0 
EBP: 0xffffd558 --> 0x0 
ESP: 0xffffd4cc --> 0x8048a67 (mov    eax,ds:0x804b060)
EIP: 0x41414141 ('AAAA')
EFLAGS: 0x10246 (carry PARITY adjust ZERO s
...
[0x080484e0]> pdf @0x080488d4
/ (fcn) fcn.080488cf 426
| --------> 0x080488cf    837c247809   cmp dword [esp+0x78], 0x9
|- fcn.08048a40 421
|       ,=< 0x080488d4    0f8761010000 ja 0x8048a3b
|

### analysis: Write-up (command 3)

by polym This writeup is based on following writeups: To reproduce the writeup and test it locally, the binary provided needs a file named flag in the same directory containing the flag: We extract a binary from the gzipped compressed tar archive using tar xvf forgot-<REDACTED_HASH>.tar.gz. Using file, we see that we are dealing with an i386 32 bit stripped ELF: Using gdb-peda or checksec, we find out what kind of security is enabled: NX enabled - so we can't execute shellcode o

```bash
checksec --file ./forgot
RELRO           STACK CANARY      NX            PIE             RPATH      RUNPATH      FILE
Partial RELRO   No canary found   NX enabled    No PIE          No RPATH   No RUNPATH   ./forgot

gdb-peda$ checksec
CANARY    : disabled
FORTIFY   : disabled
NX        : ENABLED
PIE       : disabled
RELRO     : Partial
```

**Expected:** Reading symbols from ./forgot...(no debugging symbols found)...done.
gdb-peda$ r
Starting program: /home/vbox/pwn/tasks/backdoor-forgot/public/FORGOT/forgot 
What is your name?
> AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

Hi AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA

                        Finite-State Automaton

I have implemented a robust FSA to validate email addresses
Throw a string at me and I will let you know if it is a valid email address

                                Cheers!

I should give you a pointer perhaps. Here: 8048654

Enter the string to be validate
> 
Program received signal SIGSEGV, Segmentation fault.
[----------------------------------registers-----------------------------------]
EAX: 0x41414141 ('AAAA')
EBX: 0x45 ('E')
ECX: 0x20 (' ')
EDX: 0x5 
ESI: 0x0 
EDI: 0x0 
EBP: 0xffffd558 --> 0x0 
ESP: 0xffffd4cc --> 0x8048a67 (mov    eax,ds:0x804b060)
EIP: 0x41414141 ('AAAA')
EFLAGS: 0x10246 (carry PARITY adjust ZERO s
...
[0x080484e0]> pdf @0x080488d4
/ (fcn) fcn.080488cf 426
| --------> 0x080488cf    837c247809   cmp dword [esp+0x78], 0x9
|- fcn.08048a40 421
|       ,=< 0x080488d4    0f8761010000 ja 0x8048a3b
|

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `backdoor-ctf-2015/exploit/forgot/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/backdoor-ctf-2015/exploit/forgot/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
