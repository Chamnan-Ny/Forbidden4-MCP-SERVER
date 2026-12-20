# Csaw 2017 Quasl SVC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-01BEA5C4DB87A4DA`
> Repository: guyinatuxedo/nightmare
> Original path: modules/08-bof_dynamic/csawquals17_svc/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/08-bof_dynamic/csawquals17_svc/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Csaw 2017 Quasl SVC.

## Concept

Public write-up for Csaw 2017 Quasl SVC.

## Objective

Reproduce the documented solution for Csaw 2017 Quasl SVC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, gdb, checksec, file, ghidra

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file svc
svc: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/l, for GNU/Linux 2.6.32, BuildID[sha1]=8585d22b995d2e1ab76bd520f7826370df71e0b6, stripped
pwn checksec svc
[*] '/Hackery/course/content/ctf_course/modules/bof_dynamic/csawquals17_svc/svc'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    Canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
./svc
-------------------------
[*]SCV GOOD TO GO,SIR....
-------------------------
1.FEED SCV....
2.REVIEW THE FOOD....
3.MINE MINERALS....
-------------------------
>>1
-------------------------
[*]SCV IS ALWAYS HUNGRY.....
-------------------------
[*]GIVE HIM SOME FOOD.......
-------------------------
>>15935728
-------------------------
[*]SCV GOOD TO GO,SIR....
-------------------------
1.FEED SCV....
2.REVIEW THE FOOD....
3.MINE MINERALS....
-------------------------
>>2
-------------------------
[*]REVIEW THE FOOD...........
-------------------------
[*]PLEASE TREAT HIM WELL.....
-------------------------
15935728
�k8
-------------------------
[*]SCV GOOD TO GO,SIR....
-------------------------
1.FEED SCV....
2.REVIEW THE FOOD....
3.MINE MINERALS....
-------------------------
>>3
[*]BYE ~ TIME TO MINE MIENRALS...
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
undefined8 menu(void)

{
  long lVar1;
  bool bVar2;
  basic_ostream *this;
  long in_FS_OFFSET;
  int menuChoice;
  char input [168];
  long stackCanary;
  
  lVar1 = *(long *)(in_FS_OFFSET + 0x28);
  setvbuf(stdout,(char *)0x0,2,0);
  setvbuf(stdin,(char *)0x0,2,0);
  menuChoice = 0;
  bVar2 = true;
  while (bVar2) {
    this = operator>((basic_ostream *)cout,"-------------------------");
    operator> *)this,endl>)
    ;
    this = operator>((basic_ostream *)cout,"[*]SCV GOOD TO GO,SIR....");
    operator> *)this,endl>)
    ;
    this = operator>((basic_ostream *)cout,"-------------------------");
    operator> *)this,endl>)
    ;
    this = operator>((basic_ostream *)cout,"1.FEED SCV....");
    operator> *)this,endl>)
    ;
    this = operator>((basic_ostream *)cout,"2

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
while (bVar2) {
    this = operator>((basic_ostream *)cout,"-------------------------");

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
operator>((basic_ostream *)cout,">>");
    operator>>((basic_istream> *)cin,&menuChoice);
    if (menuChoice == 2) {

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
operator>((basic_ostream *)cout,">>");
          read(0,input,0xf8);

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** Breakpoint 1, 0x0000000000400cd3 in ?? ()
gef➤  i f
Stack level 0, frame at 0x7fffffffded0:
 rip = 0x400cd3; saved rip = 0x7ffff767cb97
 called by frame at 0x7fffffffdf90
 Arglist at 0x7fffffffddf8, args: 
 Locals at 0x7fffffffddf8, Previous frame's sp is 0x7fffffffded0
 Saved registers:
  rbp at 0x7fffffffdec0, rip at 0x7fffffffdec8
gef➤  search-pattern 15935728
[+] Searching '15935728' in memory
[+] In '[stack]'(0x7ffffffde000-0x7ffffffff000), permission=rw-
  0x7fffffffde10 - 0x7fffffffde18  →   "15935728[...]"

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/08-bof_dynamic/csawquals17_svc/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/08-bof_dynamic/csawquals17_svc/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
