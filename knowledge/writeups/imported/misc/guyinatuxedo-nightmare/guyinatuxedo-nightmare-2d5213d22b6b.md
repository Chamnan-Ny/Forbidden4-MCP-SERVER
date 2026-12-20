# Introduction to Assembly

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B6BD899BEF618A71`
> Repository: guyinatuxedo/nightmare
> Original path: modules/01-intro_assembly/assembly/readme.md
> Source: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/01-intro_assembly/assembly/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

So first off, what is assembly code? Assembly code is the code that is actually run on your computer by the processor. For instance take some C code: This code is not what runs. This code is compiled into assembly code, which looks like this: The purpose of languages like C, is that we can program without having to really deal with assembly code. We write code that is handed to a compiler, and the compiler takes that code and generates assembly code that will accomplish whatever the C code tells it to. Then the assembly code is what is actually ran on the processor. Since this is the code that is actually ran, it helps to understand it. Also since most of the time we are handed compiled bina

## Concept

So first off, what is assembly code? Assembly code is the code that is actually run on your computer by the processor. For instance take some C code: This code is not what runs. This code is compiled into assembly code, which looks like this: The purpose of languages like C, is that we can program without having to really deal with assembly code. We write code that is handed to a compiler, and the compiler takes that code and generates assembly code that will accomplish whatever the C code tells it to. Then the assembly code is what is actually ran on the processor. Since this is the code that is actually ran, it helps to understand it. Also since most of the time we are handed compiled bina

## Objective

Reproduce the documented solution for Introduction to Assembly and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Compiling
- Compiling (command 2)
- Registers
- Registers (command 2)

## Tools

ghidra

## Phases

### analysis: Compiling

So first off, what is assembly code? Assembly code is the code that is actually run on your computer by the processor. For instance take some C code: This code is not what runs. This code is compiled into assembly code, which looks like this: The purpose of languages like C, is that we can program without having to really deal with assembly code. We write code that is handed to a compiler, and the compiler takes that code and generates assembly code that will accomplish whatever the C code tells

```text
#include 

void main(void)
{
    puts("Hello World!");
}
```

### analysis: Compiling (command 2)

So first off, what is assembly code? Assembly code is the code that is actually run on your computer by the processor. For instance take some C code: This code is not what runs. This code is compiled into assembly code, which looks like this: The purpose of languages like C, is that we can program without having to really deal with assembly code. We write code that is handed to a compiler, and the compiler takes that code and generates assembly code that will accomplish whatever the C code tells

Documented artifact:
0000000000001135 :
    1135:       55                      push   rbp
    1136:       48 89 e5                mov    rbp,rsp
    1139:       48 8d 3d c4 0e 00 00    lea    rdi,[rip+0xec4]        # 2004 
    1140:       e8 eb fe ff ff          call   1030 
    1145:       90                      nop
    1146:       5d                      pop    rbp
    1147:       c3                      ret
    1148:       0f 1f 84 00 00 00 00    nop    DWORD PTR [rax+rax*1+0x0]
    114f:       00

### analysis: Registers

Registers are essentially places that the processor can store memory. You can think of them as buckets which the processor can store information in. Here is a list of the x64 registers, and what their common use cases are. In x64 linux arguments to a function are passed in via registers. The first few args are passed in by these registers: With the x86 elf architecture, arguments are passed onto the stack. Also, as you may know, in C, functions can return a value. In x64, this value is passed in

Documented artifact:
rbp: Base Pointer, points to the bottom of the current stack frame
rsp: Stack Pointer, points to the top of the current stack frame
rip: Instruction Pointer, points to the instruction to be executed

General Purpose Registers
These can be used for a variety of different things.
rax:
rbx:
rcx:
rdx:
rsi:
rdi:
r8:
r9:
r10:
r11:
r12:
r13:
r14:
r15:

**Expected:** return a value.

### analysis: Registers (command 2)

Registers are essentially places that the processor can store memory. You can think of them as buckets which the processor can store information in. Here is a list of the x64 registers, and what their common use cases are. In x64 linux arguments to a function are passed in via registers. The first few args are passed in by these registers: With the x86 elf architecture, arguments are passed onto the stack. Also, as you may know, in C, functions can return a value. In x64, this value is passed in

Documented artifact:
rdi:    First Argument
rsi:    Second Argument
rdx:    Third Argument
rcx:    Fourth Argument
r8:     Fifth Argument
r9:     Sixth Argument

**Expected:** return a value.

### analysis: Registers (command 3)

Registers are essentially places that the processor can store memory. You can think of them as buckets which the processor can store information in. Here is a list of the x64 registers, and what their common use cases are. In x64 linux arguments to a function are passed in via registers. The first few args are passed in by these registers: With the x86 elf architecture, arguments are passed onto the stack. Also, as you may know, in C, functions can return a value. In x64, this value is passed in

Documented artifact:
+-----------------+---------------+---------------+------------+
| 8 Byte Register | Lower 4 Bytes | Lower 2 Bytes | Lower Byte |
+-----------------+---------------+---------------+------------+
|   rbp           |     ebp       |     bp        |     bpl    |
|   rsp           |     esp       |     sp        |     spl    |
|   rip           |     eip       |               |            |
|   rax           |     eax       |     ax        |     al     |
|   rbx           |     ebx       |     bx        |     bl     |
|   rcx           |     ecx       |     cx        |     cl     |
|   rdx           |     edx       |     dx        |     dl     |
|   rsi           |     esi       |     si        |     sil    |
|   rdi           |     edi       |     di        |     dil    |
|   r8            |     r8d       |     r8w       |     r8b    |
|   r9            |     r9d       |     r9w       |     r9b    |
|   r10           |     r10d      |     r10w      |     r10b   |
|

**Expected:** return a value.

### analysis: Stacks

Now one of the most common memory regions you will be dealing with is the stack. It is where local function variables in the code are stored. For instance, in this code the variable x is stored in the stack: Now we can see it is stored on the stack at rbp-0x4. Now values on the stack are moved on by either pushing them onto the stack, or popping them off. That is the only way to add or remove values from the stack, as it is a FILO(First In, Last Out) data structure. However, we can read and refe

```text
#include 

void main(void)
{
    int x = 5;
    puts("hi");
}
```

### analysis: Stacks (command 2)

Now one of the most common memory regions you will be dealing with is the stack. It is where local function variables in the code are stored. For instance, in this code the variable x is stored in the stack: Now we can see it is stored on the stack at rbp-0x4. Now values on the stack are moved on by either pushing them onto the stack, or popping them off. That is the only way to add or remove values from the stack, as it is a FILO(First In, Last Out) data structure. However, we can read and refe

Documented artifact:
0000000000001135 :
    1135:       55                      push   rbp
    1136:       48 89 e5                mov    rbp,rsp
    1139:       48 83 ec 10             sub    rsp,0x10
    113d:       c7 45 fc 05 00 00 00    mov    DWORD PTR [rbp-0x4],0x5
    1144:       48 8d 3d b9 0e 00 00    lea    rdi,[rip+0xeb9]        # 2004 
    114b:       e8 e0 fe ff ff          call   1030 
    1150:       90                      nop
    1151:       c9                      leave
    1152:       c3                      ret
    1153:       66 2e 0f 1f 84 00 00    nop    WORD PTR cs:[rax+rax*1+0x0]
    115a:       00 00 00
    115d:       0f 1f 00                nop    DWORD PTR [rax]

### flag_recovery: Flags

There is one register that contains flags. A flag is a particular bit of this register. If it is set or not typically means something. Here is the list of flags. There are other flags then the one listed, however we really don't deal with them too much (and out of these, there are only a few we actively deal with). If you want to hear more about this, check out: Book on x86 Assembly and Architecture

Documented artifact:
00:     Carry Flag
01:     always 1
02:     Parity Flag
03:     always 0
04:     Adjust Flag
05:     always 0
06:     Zero Flag
07:     Sign Flag
08:     Trap Flag
09:     Interruption Flag
10:     Direction Flag
11:     Overflow Flag
12:     I/O Privilege Field lower bit
13:     I/O Privilege Field higher bit
14:     Nested Task Flag
16:     Resume Flag

### analysis: mov

The move instruction just moves data from one register to another. For instance: This will just move the data from the rdx register to the rax register. Note that the data is moved into the *first* argument, not the second.

**Expected:** mov rax, rdx

### analysis: dereference

If you ever see brackets like [], they are meant to dereference, which deals with pointers. A pointer is a value that points to a particular memory address (it is a memory address). Dereferencing a pointer means to treat a pointer like the value it points to. Put another way, a pointer is a variable that holds a memory address, and to dereference that pointer means you are accessing the value stored at that memory address. For instance: Will move the value pointed to by rdx into the rax register

**Expected:** mov rax, [rdx]
...
mov [rax], rdx

### analysis: lea

The lea instruction calculates the address of the second operand, and moves that address in the first. For instance: This will move the address rbx+0x10 into the rdi register.

**Expected:** lea rdi, [rbx+0x10]

### analysis: add

This just adds the two values together, and stores the sum in the first argument. For instance: That will add the value of rdx to rax, setting rax equal to rax + rdx.

**Expected:** add rax, rdx

## Source

- Repository: `guyinatuxedo/nightmare`
- Path: `modules/01-intro_assembly/assembly/readme.md`
- Commit: `c1d643aeade6893944fea413694dbd46f56fa197`
- URL: https://github.com/guyinatuxedo/nightmare/blob/c1d643aeade6893944fea413694dbd46f56fa197/modules/01-intro_assembly/assembly/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
