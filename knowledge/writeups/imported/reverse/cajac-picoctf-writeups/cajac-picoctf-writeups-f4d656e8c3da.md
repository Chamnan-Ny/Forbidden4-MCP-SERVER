# not crypto

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C001D8F9AD65E5C5`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoMini_by_redpwn/Reverse_Engineering/not_crypto.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_redpwn/Reverse_Engineering/not_crypto.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** hard

## Description

Challenge link: https://learn.cylabacademy.org/library/222

## Concept

Let's start by checking the given file with file So it is a 64-bit ELF binary, it is a PIE (position-independent executable) and it's stripped. Now let's run the file and see what happens Not much action there at all. I tried different inputs and sometimes I got the message Nope, come back later And why not check for other strings? The string Yep, that's it! looks very promising. Let's keep an eye out for that! I also tried to run strace No new information from that unfortunately.

## Objective

Reproduce the documented solution for not crypto and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Basic file analysis
- Basic file analysis (command 2)
- Basic file analysis (command 3)

## Tools

gdb, strings, file, ghidra, strace

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/222

**Expected:** Level: Hard
Points: 150
Tags: picoMini by redpwn, Reverse Engineering
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: ASPHYXIA

Description:
there's crypto in here but the challenge is not crypto... 🤔

Hints:
(None)

### analysis: Basic file analysis

Let's start by checking the given file with file So it is a 64-bit ELF binary, it is a PIE (position-independent executable) and it's stripped. Now let's run the file and see what happens Not much action there at all. I tried different inputs and sometimes I got the message Nope, come back later And why not check for other strings? The string Yep, that's it! looks very promising. Let's keep an eye out for that! I also tried to run strace No new information from that unfortunately.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto]
└─$ file not-crypto
not-crypto: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=1f838db474ea41305b3181bc0acdc8231273189d, for GNU/Linux 4.4.0, stripped
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto]
└─$ strings -n 8 ./not-crypto
/lib64/ld-linux-x86-64.so.2
__cxa_finalize
__libc_start_main
__stack_chk_fail
libc.so.6
GLIBC_2.4
GLIBC_2.2.5
_ITM_deregisterTMCloneTable
__gmon_start__
_ITM_registerTMCloneTable
AVAUATUSH
\$ H9\$0u
[]A\A]A^A_
2\$S2D$P@2t$ZD
2\$VD2d$^D
\$[D2L$RD2T$TD
D2D$]@2t$\
[]A\A]A^A_
I heard you wanted to bargain for a flag... whatcha got?
Nope, come back later
Yep, that's it!
GCC: (GNU) 10.2.0
.shstrtab
.note.gnu.property
.note.gnu.build-id
.note.ABI-tag
.gnu.hash
.gnu.version
.gnu.version_r
.rela.dyn
.rela.plt
.eh_frame_hdr
.eh_frame
.init_array
.fini_array
.dynamic
.got.plt
.comment

### analysis: Basic file analysis (command 2)

Let's start by checking the given file with file So it is a 64-bit ELF binary, it is a PIE (position-independent executable) and it's stripped. Now let's run the file and see what happens Not much action there at all. I tried different inputs and sometimes I got the message Nope, come back later And why not check for other strings? The string Yep, that's it! looks very promising. Let's keep an eye out for that! I also tried to run strace No new information from that unfortunately.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto]
└─$ ./not-crypto
I heard you wanted to bargain for a flag... whatcha got?
aaaaaaaaaaaaaaaaaaaaaaa
bbbbbbbbbbbbbbbbbbbbbbb
ccccc
ddd
^C
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto]
└─$ strings -n 8 ./not-crypto
/lib64/ld-linux-x86-64.so.2
__cxa_finalize
__libc_start_main
__stack_chk_fail
libc.so.6
GLIBC_2.4
GLIBC_2.2.5
_ITM_deregisterTMCloneTable
__gmon_start__
_ITM_registerTMCloneTable
AVAUATUSH
\$ H9\$0u
[]A\A]A^A_
2\$S2D$P@2t$ZD
2\$VD2d$^D
\$[D2L$RD2T$TD
D2D$]@2t$\
[]A\A]A^A_
I heard you wanted to bargain for a flag... whatcha got?
Nope, come back later
Yep, that's it!
GCC: (GNU) 10.2.0
.shstrtab
.note.gnu.property
.note.gnu.build-id
.note.ABI-tag
.gnu.hash
.gnu.version
.gnu.version_r
.rela.dyn
.rela.plt
.eh_frame_hdr
.eh_frame
.init_array
.fini_array
.dynamic
.got.plt
.comment

### analysis: Basic file analysis (command 3)

Let's start by checking the given file with file So it is a 64-bit ELF binary, it is a PIE (position-independent executable) and it's stripped. Now let's run the file and see what happens Not much action there at all. I tried different inputs and sometimes I got the message Nope, come back later And why not check for other strings? The string Yep, that's it! looks very promising. Let's keep an eye out for that! I also tried to run strace No new information from that unfortunately.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto]
└─$ ./not-crypto
I heard you wanted to bargain for a flag... whatcha got?
test
mooooooore
even mooooooooooooooooooooore data
bbbbbbbbbbbbbbbbbbbbb
Nope, come back later
```

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto]
└─$ strings -n 8 ./not-crypto
/lib64/ld-linux-x86-64.so.2
__cxa_finalize
__libc_start_main
__stack_chk_fail
libc.so.6
GLIBC_2.4
GLIBC_2.2.5
_ITM_deregisterTMCloneTable
__gmon_start__
_ITM_registerTMCloneTable
AVAUATUSH
\$ H9\$0u
[]A\A]A^A_
2\$S2D$P@2t$ZD
2\$VD2d$^D
\$[D2L$RD2T$TD
D2D$]@2t$\
[]A\A]A^A_
I heard you wanted to bargain for a flag... whatcha got?
Nope, come back later
Yep, that's it!
GCC: (GNU) 10.2.0
.shstrtab
.note.gnu.property
.note.gnu.build-id
.note.ABI-tag
.gnu.hash
.gnu.version
.gnu.version_r
.rela.dyn
.rela.plt
.eh_frame_hdr
.eh_frame
.init_array
.fini_array
.dynamic
.got.plt
.comment

### analysis: Decompile the file in Ghidra

Then let's decompile the file in Ghidra and study the code. Import the file in Ghidra and analyze it with the default settings. Double-click on each function to show the decompiled version of it. The most promising function is this one FUN_00101070 A bit from the beginning there is a call to fread It reads 0x40 or decimal 64 bytes of input. That's probably why the program didn't always give me an output message. And at the end of the function we see the string Yep, that's it! after a call to mem

```c
_local_a8 = _DAT_001021b0;
  fread(local_198,1,0x40,stdin);
  local_88 = _DAT_001021c0;
```

**Expected:** int FUN_00101070(void)

{
  byte *pbVar1;
  undefined auVar2 [16];
  undefined auVar3 [16];
  undefined auVar4 [16];
  undefined auVar5 [16];
  undefined auVar6 [16];
  undefined auVar7 [16];
  undefined auVar8 [16];
  byte bVar9;
  byte bVar10;
  byte bVar11;
  byte bVar12;
  byte bVar13;
  byte bVar14;
  byte bVar15;
  byte bVar16;
  byte bVar17;
  byte bVar18;
  uint uVar19;
  uint6 uVar20;
  unkuint10 Var21;
  undefined auVar22 [12];
  undefined auVar23 [14];
  int iVar24;
  undefined4 uVar25;
  byte *pbVar26;
  byte bVar27;
  byte bVar28;
  byte bVar29;
  long lVar30;
  byte bVar31;
  byte bVar32;
  byte bVar33;
  ulong uVar34;
  byte bVar35;
  uint uVar36;
  ulong uVar37;
  byte bVar38;
  byte bVar39;
  byte bVar40;
  byte bVar41;
  byte bVar42;
  byte bVar43;
  byte bVar44;
  byte bVar45;
  byte *pbVar46;
  long in_FS_OFFSET;
  byte local_1fe;
  byte local_1fd;
  uint local_1fc;
  uint local_1f8;
  byte local_1f4;
  byte local_1f3;
  byte local_1f2;
  byte local_1f1;
  byte loca

### analysis: Decompile the file in Ghidra (command 2)

Then let's decompile the file in Ghidra and study the code. Import the file in Ghidra and analyze it with the default settings. Double-click on each function to show the decompiled version of it. The most promising function is this one FUN_00101070 A bit from the beginning there is a call to fread It reads 0x40 or decimal 64 bytes of input. That's probably why the program didn't always give me an output message. And at the end of the function we see the string Yep, that's it! after a call to mem

```c
iVar24 = memcmp(local_88,local_198,0x40);
      if (iVar24 == 0) {
        puts("Yep, that\'s it!");
      }
```

**Expected:** int FUN_00101070(void)

{
  byte *pbVar1;
  undefined auVar2 [16];
  undefined auVar3 [16];
  undefined auVar4 [16];
  undefined auVar5 [16];
  undefined auVar6 [16];
  undefined auVar7 [16];
  undefined auVar8 [16];
  byte bVar9;
  byte bVar10;
  byte bVar11;
  byte bVar12;
  byte bVar13;
  byte bVar14;
  byte bVar15;
  byte bVar16;
  byte bVar17;
  byte bVar18;
  uint uVar19;
  uint6 uVar20;
  unkuint10 Var21;
  undefined auVar22 [12];
  undefined auVar23 [14];
  int iVar24;
  undefined4 uVar25;
  byte *pbVar26;
  byte bVar27;
  byte bVar28;
  byte bVar29;
  long lVar30;
  byte bVar31;
  byte bVar32;
  byte bVar33;
  ulong uVar34;
  byte bVar35;
  uint uVar36;
  ulong uVar37;
  byte bVar38;
  byte bVar39;
  byte bVar40;
  byte bVar41;
  byte bVar42;
  byte bVar43;
  byte bVar44;
  byte bVar45;
  byte *pbVar46;
  long in_FS_OFFSET;
  byte local_1fe;
  byte local_1fd;
  uint local_1fc;
  uint local_1f8;
  byte local_1f4;
  byte local_1f3;
  byte local_1f2;
  byte local_1f1;
  byte loca

### analysis: Find out where to set the breakpoint

Let's try to set a breakpoint and read what is compared in memory with memcmp. First I tried to set a breakpoint at the beginning of the memcmp function with break memcmp but that didn't reveal any flags. Can we set a breakpoint at the call to memcmp instead? But there is a slight problem. Since the program is a PIE we only have relative offsets in Ghidra We need to find out where the program is loaded in memory. Run gdb -q not-crypto then execute starti to start the program and break at the fir

**Expected:** 001013b4 48 8b 7c        MOV        RDI,qword ptr [RSP + local_1c0]
                 24 48
        001013b9 e8 a2 fc        CALL       ::memcmp                               int memcmp(void * __s1, void * _
                 ff ff
        001013be 41 89 c4        MOV        R12D,EAX
...
gef➤  vmmap
[ Legend:  Code | Heap | Stack ]
Start              End                Offset             Perm Path
0x0000555555554000 0x0000555555555000 0x0000000000000000 r-- /mnt/hgfs/CTFs/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto/not-crypto
0x0000555555555000 0x0000555555556000 0x0000000000001000 r-x /mnt/hgfs/CTFs/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto/not-crypto
0x0000555555556000 0x0000555555557000 0x0000000000002000 r-- /mnt/hgfs/CTFs/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto/not-crypto
0x0000555555557000 0x0000555555559000 0x0000000000002000 rw- /mnt/hgfs/CTFs/picoCTF/picoMini_by_redpwn/Reverse_Engineering/not_crypto/not-crypto
0x00007ffff7fc5000 0x00007ffff7fc9000 0x0000000000000000 r-- [vvar]
0x00007ffff7fc9000 0x00007ffff7fcb000 0x0000000000000000 r-x [vdso]
0x00007ffff7fcb000 0x00007ffff7fcc000 0x0000000000000000 r-- /usr/lib/x86_6

### flag_recovery: Set breakpoint in GDB and run to get the flag

Now we know that we should break at 0x5555555553b9. Restart GDB and set this as a breakpoint Then run again and input some random data. When we hit the breakpoint we see a partial flag pointed to by the RDI register Get the full flag with For additional information, please see the references below.

**Expected:** gef➤  break *0x5555555553b9
Breakpoint 1 at 0x5555555553b9
...
memcmp@plt (
   $rdi = 0x00007fffffffdcb0 → "<REDACTED_FLAG>",
   $rsi = 0x00007fffffffdba0 → "dfgfdgdf\ndfgdfgdfgdfggfgdfgdfgd\ndfgertgwrsdfvdfg[...]",
   $rdx = 0x0000000000000040
)
...
gef➤  x/s $rdi
0x7fffffffdcb0: "<REDACTED_FLAG>\n"

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoMini_by_redpwn/Reverse_Engineering/not_crypto.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoMini_by_redpwn/Reverse_Engineering/not_crypto.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
