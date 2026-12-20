# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46D4243700F60285`
> Repository: Cajac/picoCTF-Writeups
> Original path: Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_2.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/396

## Concept

Challenge link: https://learn.cylabacademy.org/library/396

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

gdb, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/396

**Expected:** Level: Medium
Points: 100
Tags: Challenge Library Exclusive, Reverse Engineering, X86_64
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Can you figure out what is in the eax register at the end of the main function?

Put your answer in the picoCTF flag format: <REDACTED_FLAG>
If the answer was 0x11 your flag would be <REDACTED_FLAG>

Hints:
1. You could calculate eax yourself, or you could set a breakpoint for after the calculcation and inspect eax to let the program do the heavy-lifting for you.

### exploitation: Solution

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. Then disassemble the main function Set a breakpoint at and then run the program. bash (gdb) break *main+59 Breakpoint 1 at 0x401141 (gdb) r Starting program: /CTFs/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_2/debugger0_b [Thread debugging using libthread_db enabled] Using host libthread

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_2]
└─$ file debugger0_b
debugger0_b: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=95b0203be2982e75dbc01d1cc25b1309f7aec5f7, for GNU/Linux 3.2.0, not stripped
```

### exploitation: Solution (command 2)

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. Then disassemble the main function Set a breakpoint at and then run the program. bash (gdb) break *main+59 Breakpoint 1 at 0x401141 (gdb) r Starting program: /CTFs/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_2/debugger0_b [Thread debugging using libthread_db enabled] Using host libthread

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_2]
└─$ gdb -q debugger0_b
Reading symbols from debugger0_b...
(No debugging symbols found in debugger0_b)
(gdb) set disassembly-flavor intel
```

### exploitation: Solution (command 3)

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. Then disassemble the main function Set a breakpoint at and then run the program. bash (gdb) break *main+59 Breakpoint 1 at 0x401141 (gdb) r Starting program: /CTFs/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_2/debugger0_b [Thread debugging using libthread_db enabled] Using host libthread

```bash
(gdb) disass main
Dump of assembler code for function main:
 0x0000000000401106 : endbr64
 0x000000000040110a : push rbp
 0x000000000040110b : mov rbp,rsp
 0x000000000040110e : mov DWORD PTR [rbp-0x14],edi
 0x0000000000401111 : mov QWORD PTR [rbp-0x20],rsi
 0x0000000000401115 : mov DWORD PTR [rbp-0x4],0x1e0da
 0x000000000040111c : mov DWORD PTR [rbp-0xc],0x25f
 0x0000000000401123 : mov DWORD PTR [rbp-0x8],0x0
 0x000000000040112a : jmp 0x401136

0x000000000040112c : mov eax,DWORD PTR [rbp-0x8]
 0x000000000040112f : add DWORD PTR [rbp-0x4],eax
 0x0000000000401132 : add DWORD PTR [rbp-0x8],0x1
 0x0000000000401136 : mov eax,DWORD PTR [rbp-0x8]
 0x0000000000401139 : cmp eax,DWORD PTR [rbp-0xc]
 0x000000000040113c : jl 0x40112c

0x000000000040113e : mov eax,DWORD PTR [rbp-0x4]
 0x0000000000401141 : pop rbp
 0x0000000000401142 : ret
End of assembler dump.
```

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/397

**Expected:** Level: Medium
Points: 100
Tags: Challenge Library Exclusive, Reverse Engineering, X86_64
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: LT 'SYREAL' JONES

Description:
Now for something a little different. 0x2262c96b is loaded into memory in the main function. 
Examine byte-wise the memory that the constant is loaded in by using the GDB command x/4xb addr. 

The flag is the four bytes as they are stored in memory. 
If you find the bytes 0x11 0x22 0x33 0x44 in the memory location, your flag would be: <REDACTED_FLAG>.

Hints:
 1. You'll need to breakpoint the instruction after the memory load.
 2. Use the gdb command x/4xb addr with the memory location as the address addr to examine.
 3. Any registers in addr should be prepended with $ like $rbp.
 4. Don't use square brackets for addr
 5. What is endianness?

### exploitation: Solution

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. Then disassemble the main function Set a breakpoint at and then run the program. bash (gdb) break *main+25 Breakpoint 1 at 0x40111f (gdb) r Starting program: /CTFs/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_3/debugger0_c [Thread debugging using libthread_db enabled] Using host libthread

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_3]
└─$ file debugger0_c
debugger0_c: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=a10a8fa896351748020d158a4e18bb4be15cd3aa, for GNU/Linux 3.2.0, not stripped
```

### exploitation: Solution (command 2)

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. Then disassemble the main function Set a breakpoint at and then run the program. bash (gdb) break *main+25 Breakpoint 1 at 0x40111f (gdb) r Starting program: /CTFs/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_3/debugger0_c [Thread debugging using libthread_db enabled] Using host libthread

```bash
┌──(kali㉿kali)-[/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_3]
└─$ gdb -q debugger0_c
Reading symbols from debugger0_c...
(No debugging symbols found in debugger0_c)
(gdb) set disassembly-flavor intel
```

### exploitation: Solution (command 3)

Start by checking the file type with file. The file isn't stripped of debug information which makes it easier to debug. Start GDB in quiet mode and then set the disassembly format to Intel, which I prefer. Then disassemble the main function Set a breakpoint at and then run the program. bash (gdb) break *main+25 Breakpoint 1 at 0x40111f (gdb) r Starting program: /CTFs/picoCTF/picoGym/Reverse_Engineering/GDB_baby_step_3/debugger0_c [Thread debugging using libthread_db enabled] Using host libthread

```bash
(gdb) disass main
Dump of assembler code for function main:
 0x0000000000401106 : endbr64
 0x000000000040110a : push rbp
 0x000000000040110b : mov rbp,rsp
 0x000000000040110e : mov DWORD PTR [rbp-0x14],edi
 0x0000000000401111 : mov QWORD PTR [rbp-0x20],rsi
 0x0000000000401115 : mov DWORD PTR [rbp-0x4],0x2262c96b
 0x000000000040111c : mov eax,DWORD PTR [rbp-0x4]
 0x000000000040111f : pop rbp
 0x0000000000401120 : ret
End of assembler dump.
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_2.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_2.md
- Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/Challenge_Library_Exclusive/Reverse_Engineering/GDB_baby_step_3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
