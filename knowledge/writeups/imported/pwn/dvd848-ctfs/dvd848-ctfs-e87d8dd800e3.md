# Writeup - noxCTF - The Name Calculator ("Pwn" Category)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-237301869155F288`
> Repository: Dvd848/CTFs
> Original path: 2018_noxCTF/The_Name_Calculator.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_noxCTF/The_Name_Calculator.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2018 NoxCTF
**Difficulty:** 

## Description

You can calculate almost everything, why not calculate names? nc chal.noxale.com 5678 [A binary file was attached as well]*

## Concept

You can calculate almost everything, why not calculate names? nc chal.noxale.com 5678 [A binary file was attached as well]*

## Objective

Reproduce the documented solution for Writeup - noxCTF - The Name Calculator ("Pwn" Category) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

netcat, python, pwntools, gdb, file

## Phases

### exploitation: Solution:

We connect to the supplied address and receive the following output: We can then enter text, and the response is: Let's take a look at the assembly: The program reads up to 0x20 (32) bytes of the the user input into the input buffer, then compares a different buffer (magic_number) to a magic value (0x6A4B825) and if they are equal, jumps to the secretFunc. Otherwise, we get the standard output ("I've heard better"). What's the relation between input and magic_number? So input is 0x2C - 0x10 = 28

```bash
nc chal.noxale.com 5678
What is your name?
```

**Expected:** root@kali:/media/sf_CTFs/noxale/name_calc# python exploit.py 
[+] Starting local process './TheNameCalculator': pid 30144
[*] Switching to interactive mode

Say that again please
$
...
Say that again please
$ Fake Name
Your name was encrypted using the best encryption in the world
This is your new name: \x15sS\x16x\x04I:
[*] Process './TheNameCalculator' stopped with exit code 0 (pid 30144)
[*] Got EOF while reading in interactive
...
root@kali:/media/sf_CTFs/noxale/name_calc# gdb ./TheNameCalculator
[...]
Reading symbols from ./TheNameCalculator...(no debugging symbols found)...done.
>>> p/x *0x0804A024
$1 = 0x8048476
>>> disas $1,+10
Dump of assembler code from 0x8048476 to 0x8048480:
   0x08048476 :	push   0x30
   0x0804847b :	jmp    0x8048400
End of assembler dump.
>>>

### exploitation: Solution: (command 2)

We connect to the supplied address and receive the following output: We can then enter text, and the response is: Let's take a look at the assembly: The program reads up to 0x20 (32) bytes of the the user input into the input buffer, then compares a different buffer (magic_number) to a magic value (0x6A4B825) and if they are equal, jumps to the secretFunc. Otherwise, we get the standard output ("I've heard better"). What's the relation between input and magic_number? So input is 0x2C - 0x10 = 28

```bash
nc chal.noxale.com 5678
What is your name?
Fake Name
I've heard better
```

**Expected:** root@kali:/media/sf_CTFs/noxale/name_calc# python exploit.py 
[+] Starting local process './TheNameCalculator': pid 30144
[*] Switching to interactive mode

Say that again please
$
...
Say that again please
$ Fake Name
Your name was encrypted using the best encryption in the world
This is your new name: \x15sS\x16x\x04I:
[*] Process './TheNameCalculator' stopped with exit code 0 (pid 30144)
[*] Got EOF while reading in interactive
...
root@kali:/media/sf_CTFs/noxale/name_calc# gdb ./TheNameCalculator
[...]
Reading symbols from ./TheNameCalculator...(no debugging symbols found)...done.
>>> p/x *0x0804A024
$1 = 0x8048476
>>> disas $1,+10
Dump of assembler code from 0x8048476 to 0x8048480:
   0x08048476 :	push   0x30
   0x0804847b :	jmp    0x8048400
End of assembler dump.
>>>

### exploitation: Solution: (command 3)

We connect to the supplied address and receive the following output: We can then enter text, and the response is: Let's take a look at the assembly: The program reads up to 0x20 (32) bytes of the the user input into the input buffer, then compares a different buffer (magic_number) to a magic value (0x6A4B825) and if they are equal, jumps to the secretFunc. Otherwise, we get the standard output ("I've heard better"). What's the relation between input and magic_number? So input is 0x2C - 0x10 = 28

Documented artifact:
input= byte ptr -2Ch
magic_number= dword ptr -10h
var_C= dword ptr -0Ch
argc= dword ptr  8
argv= dword ptr  0Ch
envp= dword ptr  10h

**Expected:** root@kali:/media/sf_CTFs/noxale/name_calc# python exploit.py 
[+] Starting local process './TheNameCalculator': pid 30144
[*] Switching to interactive mode

Say that again please
$
...
Say that again please
$ Fake Name
Your name was encrypted using the best encryption in the world
This is your new name: \x15sS\x16x\x04I:
[*] Process './TheNameCalculator' stopped with exit code 0 (pid 30144)
[*] Got EOF while reading in interactive
...
root@kali:/media/sf_CTFs/noxale/name_calc# gdb ./TheNameCalculator
[...]
Reading symbols from ./TheNameCalculator...(no debugging symbols found)...done.
>>> p/x *0x0804A024
$1 = 0x8048476
>>> disas $1,+10
Dump of assembler code from 0x8048476 to 0x8048480:
   0x08048476 :	push   0x30
   0x0804847b :	jmp    0x8048400
End of assembler dump.
>>>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2018_noxCTF/The_Name_Calculator.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2018_noxCTF/The_Name_Calculator.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
