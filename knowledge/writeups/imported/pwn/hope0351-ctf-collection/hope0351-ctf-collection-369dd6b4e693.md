# Chapter 1: Basics

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4FFF20E44F792684`
> Repository: Hope0351/CTF-collection
> Original path: 01-pwn/archives/PwnLand/Debugging/chapter-1.md
> Source: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Debugging/chapter-1.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** CTF Collection
**Difficulty:** 

## Description

Before just jumping off to gdb, we have to check the binary we are going to debug is supported by our architecture. Let's try using it:- So, according to the file command the binary is ELF(Executable Linkable Format) made for architecture x86_64.

## Concept

Before just jumping off to gdb, we have to check the binary we are going to debug is supported by our architecture. Let's try using it:- So, according to the file command the binary is ELF(Executable Linkable Format) made for architecture x86_64.

## Objective

Reproduce the documented solution for Chapter 1: Basics and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- file` command
- Loading binary into GDB
- Running the binary
- Providing input from file:

## Tools

gdb, strings, file

## Phases

### analysis: `file` command

Before just jumping off to gdb, we have to check the binary we are going to debug is supported by our architecture. Let's try using it:- So, according to the file command the binary is ELF(Executable Linkable Format) made for architecture x86_64.

Documented artifact:
robin@oracle:PwnLand/binaries/examples$ file example1
example1: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/l, for GNU/Linux 3.2.0, BuildID[sha1]=d8aa06bfff82223ea7b66a5648f8262ebf5af626, not stripped

### analysis: Loading binary into GDB

To load a binary into gdb, we do gdb -q ./ or alternatively gdb ./ but using -q well tell gdb to do not print gdb's version. Syntax: $ gdb -q ./

Documented artifact:
robin@oracle:/media/robin/New Volume/Projects/PwnLand/binaries/examples$ gdb ./example1
Reading symbols from ./example1...(no debugging symbols found)...done.
(gdb)

### analysis: Running the binary

To run a binary after loading it to gdb, type run to run the binary or r to run it. Syntax: (gdb) r or (gdb) run

Documented artifact:
(gdb) r
Starting program: PwnLand/binaries/examples/example1 
Enter flag to validate:

### analysis: Providing input from file:-

To priovide input from any external file in the gdb enviornment, it is possible by doing following:- Syntax: (gdb) r < file Let's see it in an example for explicit clarification:-

**Expected:** robin@oracle:PwnLand/binaries/examples$ echo "lol" > pass.txt
robin@oracle:PwnLand/binaries/examples$ gdb -q ./example1
Reading symbols from ./example1...(no debugging symbols found)...done.
(gdb) r < pass.txt
Starting program: PwnLand/binaries/examples/example1 < pass.txt
Enter flag to validate: Not the valid flag.
[Inferior 1 (process 14121) exited normally]
(gdb)

### analysis: Functions and Variables

Functions list To check the functions which are present in the binary, we do info functions, alternatively we can do i functions. Let's take a look at tehe example binary:- Syntax: (gdb) info functions Variables list This feature of gdb allows us to look at global & local variables defined within the binary. Variables can be listed by info variables or alternatively i functions, let's use the example binary to have a demo:- Syntax: (gdb) info variables

Documented artifact:
(gdb) info functions 
All defined functions:

Non-debugging symbols:
0x0000000000400580  _init
0x00000000004005b0  strncmp@plt
0x00000000004005c0  puts@plt
0x00000000004005d0  __stack_chk_fail@plt
0x00000000004005e0  printf@plt
0x00000000004005f0  fgets@plt
0x0000000000400600  setvbuf@plt
0x0000000000400610  _start
0x0000000000400640  _dl_relocate_static_pie
0x0000000000400650  deregister_tm_clones
0x0000000000400680  register_tm_clones
0x00000000004006c0  __do_global_dtors_aux
0x00000000004006f0  frame_dummy
0x00000000004006f7  main
0x00000000004007c0  __libc_csu_init
0x0000000000400830  __libc_csu_fini
0x0000000000400834  _fini

### analysis: Functions and Variables (command 2)

Functions list To check the functions which are present in the binary, we do info functions, alternatively we can do i functions. Let's take a look at tehe example binary:- Syntax: (gdb) info functions Variables list This feature of gdb allows us to look at global & local variables defined within the binary. Variables can be listed by info variables or alternatively i functions, let's use the example binary to have a demo:- Syntax: (gdb) info variables

Documented artifact:
All defined variables:

Non-debugging symbols:
0x0000000000400840  _IO_stdin_used
0x000000000040089c  __GNU_EH_FRAME_HDR
0x00000000004009d4  __FRAME_END__
0x0000000000600e10  __frame_dummy_init_array_entry
0x0000000000600e10  __init_array_start
0x0000000000600e18  __do_global_dtors_aux_fini_array_entry
0x0000000000600e18  __init_array_end
0x0000000000600e20  _DYNAMIC
0x0000000000601000  _GLOBAL_OFFSET_TABLE_
0x0000000000601048  __data_start
0x0000000000601048  data_start
0x0000000000601050  __dso_handle
0x0000000000601058  __TMC_END__
0x0000000000601058  __bss_start
0x0000000000601058  _edata
0x0000000000601060  stdout
0x0000000000601060  stdout@@GLIBC_2.2.5
0x0000000000601070  stdin
0x0000000000601070  stdin@@GLIBC_2.2.5
0x0000000000601078  completed
0x0000000000601080  _end

### analysis: Disassembling functions

To disassemble a specific functions, we use disas to print the disassembly of that function. Disaasembly is the dump of the assembly instruction which were interpreted during the compilation of the binary. Syntax: (gdb) disas Firstly, we want to change to the assembly instruction format, there are twp most primary format which include AT&T syntax and Intel syntax, let's say if we are moving edi contents in eax, following are the way it'll be interpreted:- Syntax: Intel : mov eax, edi AT&T : mov

Documented artifact:
(gdb) disas main
Dump of assembler code for function main:
   0x00000000004006f7 :	push   rbp
   0x00000000004006f8 :	mov    rbp,rsp
   0x00000000004006fb :	sub    rsp,0x20
   0x00000000004006ff :	mov    rax,QWORD PTR fs:0x28
   0x0000000000400708 :	mov    QWORD PTR [rbp-0x8],rax
   0x000000000040070c :	xor    eax,eax
   0x000000000040070e :	mov    rax,QWORD PTR [rip+0x20094b]        # 0x601060 
   0x0000000000400715 :	mov    ecx,0x0
   0x000000000040071a :	mov    edx,0x2
   0x000000000040071f :	mov    esi,0x0
   0x0000000000400724 :	mov    rdi,rax
   0x0000000000400727 :	call   0x400600 
   0x000000000040072c :	lea    rax,[rip+0x111]        # 0x400844
   0x0000000000400733 :	mov    QWORD PTR [rbp-0x20],rax
   0x0000000000400737 :	lea    rdi,[rip+0x113]        # 0x400851
   0x000000000040073e :	mov    eax,0x0
   0x0000000000400743 :	call   0x4005e0 
   0x0000000000400748 :	mov    rdx,QWORD PTR [rip+0x200921]        # 0x601070 
   0x000000000040074f :	lea    rax,[r

### analysis: Breakpoints: Stopping program at certain function/instruction

Breakpoints are used to stop a program at certain instruction or functions such that to examine registers or check what is causing problem. These breakpoint pause the binary at the address, running the process in background providing an enviornment for debugging. Breakpoints in gdb can be provided by:- Breakpoint at function For setting up a breakpoint at a function, this automatically put the breakpoint at the start of function:- Syntax: (gdb) break * Alternatively: (gdb) b * To setup a breakpo

Documented artifact:
(gdb) break *main + 124
Breakpoint 1 at 0x400773

**Expected:** (gdb) b *main + 124
Breakpoint 1 at 0x400773
(gdb) r
Starting program: PwnLand/binaries/examples/example1 
Enter flag to validate: hello

Breakpoint 1, 0x0000000000400773 in main ()
(gdb) c
Continuing.
Not the valid flag.
[Inferior 1 (process 12987) exited normally]

### analysis: Breakpoints: Stopping program at certain function/instruction (command 2)

Breakpoints are used to stop a program at certain instruction or functions such that to examine registers or check what is causing problem. These breakpoint pause the binary at the address, running the process in background providing an enviornment for debugging. Breakpoints in gdb can be provided by:- Breakpoint at function For setting up a breakpoint at a function, this automatically put the breakpoint at the start of function:- Syntax: (gdb) break * Alternatively: (gdb) b * To setup a breakpo

Documented artifact:
(gdb) b *0x0000000000400773
Breakpoint 1 at 0x400773

**Expected:** (gdb) b *main + 124
Breakpoint 1 at 0x400773
(gdb) r
Starting program: PwnLand/binaries/examples/example1 
Enter flag to validate: hello

Breakpoint 1, 0x0000000000400773 in main ()
(gdb) c
Continuing.
Not the valid flag.
[Inferior 1 (process 12987) exited normally]

### analysis: Examining Memory and Registers

We can examine memory addresses, blocks and registers in gdb while the binary is in debug session. To view a memory we do:- Syntax: (gdb) x/ where n would be number of values you want to see and f being in which format you want to see. Some of the common formats includes:- x/s : This will print the string value which is stored at the . x/x : This will print the hex value stored at . x/c : This will print the character value stored at . x/d : This will print decimal value stored at . x/o : This w

Documented artifact:
0x0000000000400768 :	mov    edx,0xc
   0x000000000040076d :	mov    rsi,rcx
   0x0000000000400770 :	mov    rdi,rax
   0x0000000000400773 :	call   0x4005b0

### analysis: Examining Memory and Registers (command 2)

We can examine memory addresses, blocks and registers in gdb while the binary is in debug session. To view a memory we do:- Syntax: (gdb) x/ where n would be number of values you want to see and f being in which format you want to see. Some of the common formats includes:- x/s : This will print the string value which is stored at the . x/x : This will print the hex value stored at . x/c : This will print the character value stored at . x/d : This will print decimal value stored at . x/o : This w

Documented artifact:
(gdb) r
Starting program: PwnLand/binaries/examples/example1 
Enter flag to validate: hello

Breakpoint 1, 0x0000000000400773 in main ()
(gdb) x/s $rdi
0x7fffffffdcbb:	"hello\n"
(gdb) x/s $rsi
0x400844:	"<REDACTED_FLAG>"
(gdb) x/s $rdx
0xc:

### analysis: Examining Memory and Registers (command 3)

We can examine memory addresses, blocks and registers in gdb while the binary is in debug session. To view a memory we do:- Syntax: (gdb) x/ where n would be number of values you want to see and f being in which format you want to see. Some of the common formats includes:- x/s : This will print the string value which is stored at the . x/x : This will print the hex value stored at . x/c : This will print the character value stored at . x/d : This will print decimal value stored at . x/o : This w

Documented artifact:
(gdb) r
Starting program: PwnLand/binaries/examples/example1 
Enter flag to validate: hello

Breakpoint 1, 0x0000000000400773 in main ()
(gdb) info registers 
rax            0x7fffffffdcfb	140737488346363
rbx            0x0	0
rcx            0x400844	4196420
rdx            0xc	12
rsi            0x400844	4196420
rdi            0x7fffffffdcfb	140737488346363
rbp            0x7fffffffdd10	0x7fffffffdd10
rsp            0x7fffffffdcf0	0x7fffffffdcf0
r8             0x602266	6300262
r9             0x7ffff7fd24c0	140737353950400
r10            0x602010	6299664
r11            0x246	582
r12            0x400610	4195856
r13            0x7fffffffddf0	140737488346608
r14            0x0	0
r15            0x0	0
rip            0x400773	0x400773 
eflags         0x246	[ PF ZF IF ]
cs             0x33	51
ss             0x2b	43
ds             0x0	0
es             0x0	0
fs             0x0	0
gs             0x0	0

## Source

- Repository: `Hope0351/CTF-collection`
- Path: `01-pwn/archives/PwnLand/Debugging/chapter-1.md`
- Commit: `e11efb67c3cc20678541ccef948f8fdc52ea764d`
- URL: https://github.com/Hope0351/CTF-collection/blob/e11efb67c3cc20678541ccef948f8fdc52ea764d/01-pwn/archives/PwnLand/Debugging/chapter-1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
