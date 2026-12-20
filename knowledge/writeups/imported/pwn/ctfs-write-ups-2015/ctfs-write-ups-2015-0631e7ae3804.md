# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-10F2A5FB47BAE31B`
> Repository: ctfs/write-ups-2015
> Original path: camp-ctf-2015/pwn/hacker_level-200/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/camp-ctf-2015/pwn/hacker_level-200/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Camp CTF 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups:

## Concept

by polym This writeup is based on following writeups:

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Meta
- Meta (command 2)
- Meta (command 3)

## Tools

python, gdb, file, radare2

## Phases

### analysis: Meta

Vulnerability: Format String Hardcoded Check Evasion We are given an unstripped 32bit ELF for i386 Linux: Running the binary: We can input a name, which is then printed back to us. We open the binary in radare2 to print available functions: We see some interesting imported functions, such as fgets, printf and fread, as well as our binarys functions, all cluttered together in section..text. Fortunately, we are given the source code of our binary, hacker_level.c. We can see some interesting things

```bash
file hacker_level
hacker_level: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.32, BuildID[sha1]=29288494155b99bcb97cd3af0961c9a34d307be2, not stripped
```

**Expected:** [0x080486ea]> aa
[0x080486ea]> afl | sort -k1 | column -t
0x08048440 35 3 sym._init
0x08048480 16 2 sym.imp.setbuf
0x08048490 16 2 sym.imp.printf
0x080484a0 16 2 sym.imp.fgets
0x080484b0 16 2 sym.imp.fclose
0x080484c0 16 2 sym.imp.__stack_chk_fail
0x080484d0 16 2 sym.imp.usleep
0x080484e0 16 2 sym.imp.fread
0x080484f0 16 2 sym.imp.puts
0x08048500 16 2 loc.imp.__gmon_start__
0x08048510 16 2 sym.imp.__libc_start_main
0x08048520 16 2 sym.imp.fopen
0x08048530 476 11 section..text
0x080486ea 34 1 entry0
0x08048710 4 1 sym.__x86.get_pc_thunk.bx
0x08048720 43 4 sym.deregister_tm_clones
0x08048750 53 4 sym.register_tm_clones
0x08048790 30 3 sym.__do_global_dtors_aux
0x080487b0 43 4 sym.frame_dummy
0x080487e0 93 4 sym.__libc_csu_init
0x08048840 2 1 sym.__libc_csu_fini
0x08048844 20 1 sym._fini
...
[0x080486ea]> is | grep level
vaddr=0x0804a04c paddr=0x0000104c ord=044 fwd=NONE sz=4 bind=LOCAL type=OBJECT name=level
...
[0x080486ea]> aa
[0x080486ea]> pdf @ section..text 
 ;-- main:
 ;-- main:
 ;-- section_end..plt:
/ (fcn) section..text 476
| ; var int local_0_1 @ ebp-0x1
[...]
| 0x080485fd c70424738804. mov dword [esp], str.Hello_ ; hacker_level.c:20 printf("Hello, "); ; [0x8048873:4]=0x6c6

**Fallback:** If it fails, it just prints that we don't have the correct hacker level If it succeeds, the flag is read from flag.

### analysis: Meta (command 2)

Vulnerability: Format String Hardcoded Check Evasion We are given an unstripped 32bit ELF for i386 Linux: Running the binary: We can input a name, which is then printed back to us. We open the binary in radare2 to print available functions: We see some interesting imported functions, such as fgets, printf and fread, as well as our binarys functions, all cluttered together in section..text. Fortunately, we are given the source code of our binary, hacker_level.c. We can see some interesting things

```bash
./hacker_level
What's your name? hello
Hello, hello
Sorry, you're not leet enough to get the flag :(
Your hacker level is: 0x3076
```

**Expected:** [0x080486ea]> aa
[0x080486ea]> afl | sort -k1 | column -t
0x08048440 35 3 sym._init
0x08048480 16 2 sym.imp.setbuf
0x08048490 16 2 sym.imp.printf
0x080484a0 16 2 sym.imp.fgets
0x080484b0 16 2 sym.imp.fclose
0x080484c0 16 2 sym.imp.__stack_chk_fail
0x080484d0 16 2 sym.imp.usleep
0x080484e0 16 2 sym.imp.fread
0x080484f0 16 2 sym.imp.puts
0x08048500 16 2 loc.imp.__gmon_start__
0x08048510 16 2 sym.imp.__libc_start_main
0x08048520 16 2 sym.imp.fopen
0x08048530 476 11 section..text
0x080486ea 34 1 entry0
0x08048710 4 1 sym.__x86.get_pc_thunk.bx
0x08048720 43 4 sym.deregister_tm_clones
0x08048750 53 4 sym.register_tm_clones
0x08048790 30 3 sym.__do_global_dtors_aux
0x080487b0 43 4 sym.frame_dummy
0x080487e0 93 4 sym.__libc_csu_init
0x08048840 2 1 sym.__libc_csu_fini
0x08048844 20 1 sym._fini
...
[0x080486ea]> is | grep level
vaddr=0x0804a04c paddr=0x0000104c ord=044 fwd=NONE sz=4 bind=LOCAL type=OBJECT name=level
...
[0x080486ea]> aa
[0x080486ea]> pdf @ section..text 
 ;-- main:
 ;-- main:
 ;-- section_end..plt:
/ (fcn) section..text 476
| ; var int local_0_1 @ ebp-0x1
[...]
| 0x080485fd c70424738804. mov dword [esp], str.Hello_ ; hacker_level.c:20 printf("Hello, "); ; [0x8048873:4]=0x6c6

**Fallback:** If it fails, it just prints that we don't have the correct hacker level If it succeeds, the flag is read from flag.

### analysis: Meta (command 3)

Vulnerability: Format String Hardcoded Check Evasion We are given an unstripped 32bit ELF for i386 Linux: Running the binary: We can input a name, which is then printed back to us. We open the binary in radare2 to print available functions: We see some interesting imported functions, such as fgets, printf and fread, as well as our binarys functions, all cluttered together in section..text. Fortunately, we are given the source code of our binary, hacker_level.c. We can see some interesting things

```bash
gdb-peda$ b *0x0804860c
Breakpoint 1 at 0x804860c: file hacker_level.c, line 21.
gdb-peda$ r
Starting program: /home/vbox/pwn/tasks/camp-hackercalc/hacker_level
What's your name? AAAA%x.%x.%x
Hello, [----------------------------------registers-----------------------------------]
EAX: 0x7
EBX: 0xffffd4bc ("AAAA%x.%x.%x\n")
ECX: 0x7
EDX: 0xf7fb9898 --> 0x0
ESI: 0xffffd4c9 --> 0x0
EDI: 0xffffd4fc --> 0x0
EBP: 0xffffd568 --> 0x0
ESP: 0xffffd4a0 --> 0xffffd4bc ("AAAA%x.%x.%x\n")
EIP: 0x804860c (

: call 0x8048490

)
EFLAGS: 0x282 (carry parity adjust zero SIGN trap INTERRUPT direction overflow)
[-------------------------------------code-------------------------------------]
 0x80485fd

: mov DWORD PTR [esp],0x8048873
 0x8048604

: call 0x8048490

0x8048609

: mov DWORD PTR [esp],ebx
=> 0x804860c

: call 0x8048490

0x8048611

: mov DWORD PTR [esp],0xaae60
 0x8048618

: call 0x80484d0

0x804861d

: add esp,0x10
 0x8048620

: cmp DWORD PTR ds:0x804a04c,0xccc31337
Guessed arguments:
arg[0]: 0xffffd4bc ("AAAA%x.%x.%x\n")
[------------------------------------stack-------------------------------------]
0000| 0xffffd4a0 --> 0xffffd4bc ("AAAA%x.%x.%x\n")
0004| 0xffffd4a4 --> 0x40 ('@')
0008| 0xffffd4a8 --> 0xf7fb8c20 --> 0xfbad208b
0012| 0xffffd4ac --> 0xf7ffdaf0 --> 0xf7ffda94 --> 0xf7fbc2b8 --> 0xf7ffd938 --> 0x0
0016| 0xffffd4b0 --> 0xffffd570 --> 0x80487e0 (: push ebp)
0020| 0xffffd4b4 --> 0xf7fe57aa (cmp eax,0x0)
0024| 0xffffd4b8 --> 0xffffd520 --> 0xffffffff
0028| 0xffffd4bc ("AAAA%x.%x.%x\n")
[------------------------------------------------------------------------------]
Legend: code, data, rodata, value

Breakpoint 1, 0x0804860c in main () at hacker_level.c:21
21 printf(name);
gdb-peda$ x/20wx $esp
0xffffd4a0: 0xffffd4bc 0x00000040 0xf7fb8c20 0xf7ffdaf0
0xffffd4b0: 0xffffd570 0xf7fe57aa 0xffffd520 0x41414141
0xffffd4c0: 0x252e7825 0x78252e78 0x0000000a 0x00000000
```

**Expected:** [0x080486ea]> aa
[0x080486ea]> afl | sort -k1 | column -t
0x08048440 35 3 sym._init
0x08048480 16 2 sym.imp.setbuf
0x08048490 16 2 sym.imp.printf
0x080484a0 16 2 sym.imp.fgets
0x080484b0 16 2 sym.imp.fclose
0x080484c0 16 2 sym.imp.__stack_chk_fail
0x080484d0 16 2 sym.imp.usleep
0x080484e0 16 2 sym.imp.fread
0x080484f0 16 2 sym.imp.puts
0x08048500 16 2 loc.imp.__gmon_start__
0x08048510 16 2 sym.imp.__libc_start_main
0x08048520 16 2 sym.imp.fopen
0x08048530 476 11 section..text
0x080486ea 34 1 entry0
0x08048710 4 1 sym.__x86.get_pc_thunk.bx
0x08048720 43 4 sym.deregister_tm_clones
0x08048750 53 4 sym.register_tm_clones
0x08048790 30 3 sym.__do_global_dtors_aux
0x080487b0 43 4 sym.frame_dummy
0x080487e0 93 4 sym.__libc_csu_init
0x08048840 2 1 sym.__libc_csu_fini
0x08048844 20 1 sym._fini
...
[0x080486ea]> is | grep level
vaddr=0x0804a04c paddr=0x0000104c ord=044 fwd=NONE sz=4 bind=LOCAL type=OBJECT name=level
...
[0x080486ea]> aa
[0x080486ea]> pdf @ section..text 
 ;-- main:
 ;-- main:
 ;-- section_end..plt:
/ (fcn) section..text 476
| ; var int local_0_1 @ ebp-0x1
[...]
| 0x080485fd c70424738804. mov dword [esp], str.Hello_ ; hacker_level.c:20 printf("Hello, "); ; [0x8048873:4]=0x6c6

**Fallback:** If it fails, it just prints that we don't have the correct hacker level If it succeeds, the flag is read from flag.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `camp-ctf-2015/pwn/hacker_level-200/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/camp-ctf-2015/pwn/hacker_level-200/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
