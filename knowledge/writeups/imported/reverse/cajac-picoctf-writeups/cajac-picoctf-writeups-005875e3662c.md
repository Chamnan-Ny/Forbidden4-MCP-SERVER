# FactCheck

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-11B7A7AEE540900F`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2024/Reverse_Engineering/FactCheck.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Reverse_Engineering/FactCheck.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/416

## Concept

We start with some basic analysis of the file The file is a 64-bit ELF-binary. Next, we check for interesting strings Ah, we have a likely beginning of the flag.

## Objective

Reproduce the documented solution for FactCheck and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file analysis
- Static analysis in Ghidra
- Dynamic analysis in GDB

## Tools

python, gdb, strings, file, ghidra

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/416

**Expected:** Level: Medium
Points: 200
Tags: picoCTF 2024, Reverse Engineering, browser_webshell_solvable
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: JUNIAS BONOU
 
Description:
This binary is putting together some important piece of information... 
Can you uncover that information?

Examine this file. Do you understand its inner workings?

Hints:
(None)

### analysis: Basic file analysis

We start with some basic analysis of the file The file is a 64-bit ELF-binary. Next, we check for interesting strings Ah, we have a likely beginning of the flag.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/FactCheck]
└─$ file bin
bin: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=d134239fc06b6e50d2b04696cac10504a052fcfd, for GNU/Linux 3.2.0, not stripped
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/FactCheck]
└─$ strings -n 6 bin
/lib64/ld-linux-x86-64.so.2
libstdc++.so.6

GLIBC_2.2.5
[]A\A]A^A_
<REDACTED_FLAG>
GCC: (Ubuntu 9.4.0-1ubuntu1~20.04.2) 9.4.0
crtstuff.c

### analysis: Static analysis in Ghidra

We continue with decompiling the file in Ghidra and study the code. Import the file in Ghidra and analyze it with the default settings. Double-click on the main function to show the decompiled version of it At the beginning of the code, we again see the first part of the flag. It's rather hard to see but each line of the form corresponds to a character. You can double-click on the memory reference (DAT_0010201d) to find out what character it corresponds to. Then rename it (Rename Global) to some

```c
undefined8 main(void)

{
  char cVar1;
  char *pcVar2;
  long in_FS_OFFSET;
  allocator local_249;
  basic_string,std::allocator> local_248 [32];
  basic_string local_228 [32];
  basic_string,std::allocator> local_208 [32];
  basic_string local_1e8 [32];
  basic_string local_1c8 [32];
  basic_string local_1a8 [32];
  basic_string local_188 [32];
  basic_string local_168 [32];
  basic_string,std::allocator> local_148 [32];
  basic_string local_128 [32];
  basic_string,std::allocator> local_108 [32];
  basic_string,std::allocator> local_e8 [32];
  basic_string local_c8 [32];
  basic_string,std::allocator> local_a8 [32];
  basic_string local_88 [32];
  basic_string local_68 [32];
  basic_string,std::allocator> local_48 [40];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  std::allocator::allocator();
                    /* try { // try from 001012cf to 001012d3 has its CatchHandler @ 00101975 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_248,(allocator *)"<REDACTED_FLAG>");
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 0010130a to 0010130e has its CatchHandler @ 00101996 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_228,(allocator *)&DAT_0010201d);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101345 to 00101349 has its CatchHandler @ 001019b1 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_208,(allocator *)&DAT_0010201f);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101380 to 00101384 has its CatchHandler @ 001019cc */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_1e8,(allocator *)&DAT_00102021);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 001013bb to 001013bf has its CatchHandler @ 001019e7 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_1c8,(allocator *)&DAT_0010201d);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 001013f6 to 001013fa has its CatchHandler @ 00101a02 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_1a8,(allocator *)&DAT_00102023);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101431 to 00101435 has its CatchHandler @ 00101a1d */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_188,(allocator *)&DAT_00102025);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 0010146c to 00101470 has its CatchHandler @ 00101a38 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_168,(allocator *)&DAT_00102027);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 001014a7 to 001014ab has its CatchHandler @ 00101a53 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_148,(allocator *)&DAT_00102029);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 001014e2 to 001014e6 has its CatchHandler @ 00101a6e */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_128,(allocator *)&DAT_0010202b);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 0010151d to 00101521 has its CatchHandler @ 00101a89 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_108,(allocator *)&DAT_0010202d);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101558 to 0010155c has its CatchHandler @ 00101aa4 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_e8,(allocator
```

**Expected:** std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_228,(allocator *)&DAT_0010201d);
...
/* try { // try from 0010130a to 0010130e has its CatchHandler @ 00101996 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_228,(allocator *)&char_3);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101345 to 00101349 has its CatchHandler @ 001019b1 */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_208,(allocator *)&char_5);
  std::allocator::~allocator(&local_249);
  std::allocator::allocator();
                    /* try { // try from 00101380 to 00101384 has its CatchHandler @ 001019cc */
  std::__cxx11::basic_string,std::allocator>::basic_string
            ((char *)local_1e8,(allocator *)&char_9);
  std::allocator::~allocator(&local_249);
...
/* try { // try from 0010130a to 0010130e has its CatchHandler @ 00101996 */
  std::__cxx11::basic_string<char,

### analysis: Dynamic analysis in GDB

We start gdb with the GEF extension We want to break on the first assembly instruction after the appending of the } character, which is a relative address ending with 0x01860. First we figure out the relative offset from start of main Ah, the offset is main+1495. We set a break point there and run the program

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2024/Reverse_Engineering/FactCheck]
└─$ gdb-gef -q bin
Reading symbols from bin...
(No debugging symbols found in bin)
Error while writing index for `/mnt/hgfs/CTFs/picoCTF/picoCTF_2024/Reverse_Engineering/FactCheck/bin': No debugging symbols
GEF for linux ready, type `gef' to start, `gef config' to configure
88 commands loaded and 5 functions added for GDB 13.2 in 0.01ms using Python engine 3.11
gef➤
```

**Expected:** gef➤  disass main
Dump of assembler code for function main:
   0x0000000000001289 :     endbr64
   0x000000000000128d :     push   rbp
   0x000000000000128e :     mov    rbp,rsp
   0x0000000000001291 :     push   rbx
   0x0000000000001292 :     sub    rsp,0x248
   0x0000000000001299 :    mov    rax,QWORD PTR fs:0x28
   0x00000000000012a2 :    mov    QWORD PTR [rbp-0x18],rax

   0x0000000000001858 :  mov    rdi,rax
   0x000000000000185b :  call   0x1100 
   0x0000000000001860 :  mov    ebx,0x0
   0x0000000000001865 :  lea    rax,[rbp-0x40]
   0x0000000000001869 :  mov    rdi,rax

...
gef➤  break *main+1495
Breakpoint 1 at 0x1860
gef➤  run

### flag_recovery: Get the flag

When the program stops we have the complete flag pointed to by both the RAX and RDI registers, as well as on the stack. For additional information, please see the references below.

**Expected:** Breakpoint 1, 0x0000555555555860 in main ()
[ Legend: Modified register | Code | Heap | Stack | String ]
────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────── registers ────
$rax   : 0x00007fffffffdae0  →  0x000055555556b2d0  →  "<REDACTED_FLAG>"
$rbx   : 0xffffffce        
$rcx   : 0x21              
$rdx   : 0x2e              
$rsp   : 0x00007fffffffdad0  →  0x00007ffff7e5b370  →  0x00007ffff7d3e020  →   endbr64 
$rbp   : 0x00007fffffffdd20  →  0x0000000000000001
$rsi   : 0x7d              
$rdi   : 0x00007fffffffdae0  →  0x000055555556b2d0  →  "<REDACTED_FLAG>"
$rip   : 0x0000555555555860  →   mov ebx, 0x0
$r8    : 0x1               
$r9    : 0x0               
$r10   : 0x7               
$r11   : 0x000055555556b2b0  →  0x000000055555556b
$r12   : 0x0               
$r13   : 0x00007fffffffde48  →  0x00007fffffffe1f4  →  0x5245545f5353454c

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2024/Reverse_Engineering/FactCheck.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2024/Reverse_Engineering/FactCheck.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
