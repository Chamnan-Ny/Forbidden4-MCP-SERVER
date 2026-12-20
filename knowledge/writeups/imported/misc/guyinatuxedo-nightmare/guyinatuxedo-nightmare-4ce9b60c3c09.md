# Csaw 2017 pilot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-925440C8E1D92D00`
> Repository: guyinatuxedo/nightmare
> Original path: modules/06-bof_shellcode/csaw17_pilot/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/06-bof_shellcode/csaw17_pilot/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Csaw 2017 pilot.

## Concept

Reproduce the documented solution for Csaw 2017 pilot and recover the flag.

## Objective

Reproduce the documented solution for Csaw 2017 pilot and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, gdb, strings, file, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file pilot
pilot: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/l, for GNU/Linux 2.6.32, BuildID[sha1]=6ed26a43b94fd3ff1dd15964e4106df72c01dc6c, stripped
./pilot
[*]Welcome DropShip Pilot...
[*]I am your assitant A.I....
[*]I will be guiding you through the tutorial....
[*]As a first step, lets learn how to land at the designated location....
[*]Your mission is to lead the dropship to the right location and execute sequence of instructions to save Marines & Medics...
[*]Good Luck Pilot!....
[*]Location:0x7ffcfd6d92c0
[*]Command:15935728
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
undefined8 FUN_004009a6(void)

{
  basic_ostream *this;
  basic_ostream> *this_00;
  ssize_t sVar1;
  undefined8 uVar2;
  undefined input [32];
  
  setvbuf(stdout,(char *)0x0,2,0);
  setvbuf(stdin,(char *)0x0,2,0);
  this = operator>((basic_ostream *)cout,"[*]Welcome DropShip Pilot...");
  operator> *)this,endl>);
  this = operator>((basic_ostream *)cout,"[*]I am your assitant A.I....");
  operator> *)this,endl>);
  this = operator>
                   ((basic_ostream *)cout,"[*]I will be guiding you through the tutorial....");
  operator> *)this,endl>);
  this = operator>
                   ((basic_ostream *)cout,
                    "[*]As a first step, lets learn how to land at the designated location....");
  operator> *)this,endl>);
  this = operator<<<std--char_tr

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
sVar1 = read(0,input,0x40);

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
this = operator>((basic_ostream *)cout,"[*]Location:");
  this_00 = (basic_ostream> *)
            operator> *)this,input);
  operator>);

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
**************************************************************
                             *                          FUNCTION                          *
                             **************************************************************
                             undefined FUN_004009a6()
             undefined         AL:1           
             undefined[32]     Stack[-0x28]   input                                   XREF[2]:     00400aa4(*), 
                                                                                                   00400acf(*)  
                             FUN_004009a6                                    XREF[4]:     entry:004008cd(*), 
                                                                                          entry:004008cd(*), 00400de0, 
                                                                                          00400e80(*)  
        004009a6 55              PUSH       RBP

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** gef➤  b *0x400ae5
Breakpoint 1 at 0x400ae5
gef➤  r
Starting program: /Hackery/pod/modules/bof_shellcode/csaw17_pilot/pilot 
[*]Welcome DropShip Pilot...
[*]I am your assitant A.I....
[*]I will be guiding you through the tutorial....
[*]As a first step, lets learn how to land at the designated location....
[*]Your mission is to lead the dropship to the right location and execute sequence of instructions to save Marines & Medics...
[*]Good Luck Pilot!....
[*]Location:0x7fffffffde80
[*]Command:15935728
[ Legend: Modified register | Code | Heap | Stack | String ]
───────────────────────────────────────────────────────────────── registers ────
$rax   : 0x9               
$rbx   : 0x0               
$rcx   : 0x00007ffff776b081  →  0x5777fffff0003d48 ("H="?)
$rdx   : 0x40              
$rsp   : 0x00007fffffffde80  →  0x3832373533393531 ("15935728"?)
$rbp   : 0x00007fffffffdea0  →  0x0000000000400b90  →   push r15
$rsi   : 0x00007fffffffde80  →  0x3832373533393531 ("15935728"?)
$rdi   : 0x0               
$rip   : 0x0000000000400ae5  →   cmp rax, 0x4
$r8    : 0x0               
$r9    : 0x00007ffff7fd7d00  →  0x00007ffff7fd7d00  →  [loop detected]
$r10   : 0x6               
$r11   : 0x246

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/06-bof_shellcode/csaw17_pilot/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/06-bof_shellcode/csaw17_pilot/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
