# pre

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-702279FD5B9F320E`
> Repository: jesusgavancho/obsidian
> Original path: books/pre.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/books/pre.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features; it is the state in which modern operating systems execute. Most operating systems on the x86/x64 platform run in protected mode and rarely, if ever, switch back to real mode. General Purpose Registe

## Concept

x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features; it is the state in which modern operating systems execute. Most operating systems on the x86/x64 platform run in protected mode and rarely, if ever, switch back to real mode. General Purpose Registe

## Objective

Reproduce the documented solution for pre and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- x86 and x64
- x86 and x64 (command 2)
- x86 and x64 (command 3)
- ARM

## Tools

radare2

## Phases

### analysis: x86 and x64

x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features

Documented artifact:
xor al, al
mov ebx, edi
repne scasb
sub edi, ebx

**Expected:** TBD

### analysis: x86 and x64 (command 2)

x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features

Documented artifact:
mov edi, [ebp+8]    ; edi = [ebp+8] (address of a str)
mov edx, edi        ; edx = edi (duplicate address)
xor eax, eax        ; eax = 0 (null-byte)
or ecx, 0FFFFFFFFh  ; ecx = -1 (no. of repititions)
repne scasb         ; while(edi!=null && ecx!=0) { edi++; ecx--; }
add ecx, 2          ; ecx+=2 (starting at -1 and null byte)
neg ecx             ; ecx = -ecx (length of string is positive)
mov al, [ebp+0Ch]   ; al = [ebp+0Ch] (value of a chr)
mov edi, edx        ; edi = edx (back to original str)
rep stosb           ; while(ecx!=0) { edi=al; ecx-- }
mov eax, edx        ; eax = edx

**Expected:** TBD

### analysis: x86 and x64 (command 3)

x86: It is a little-endian architecture based on the Intel 8086 processor released in 1978. Supports the concept of privilege separation through an abstraction called ring level. User-mode applications run in ring 3, and the kernel in ring 0. The ring level is encoded in the CS register and called CPL. Real mode is the processor state when it is first powered on and only supports a 16-bit instruction set. Protected mode is the processor state supporting virtual memory, paging, and other features

Documented artifact:
IMUL reg/mem — Same as MUL (stored in AX, DX:AX, EDX:EAX)
IMUL reg1, reg2/mem — reg1 = reg1 * reg2/mem
IMUL reg1, reg2/mem, imm — reg1 = reg2 * imm

**Expected:** TBD

### analysis: ARM

ARM families and architectures (source): History: The Wikipedia article on arm seems interesting. Arm, previously Advanced RISC Machine, originally Acorn RISC Machine. Keil is a German software subsidiary of ARM. The first version of the architecture was introduced in 1985, starting from ARMv1 to the latest ARMv8-a. While Intel and AMD manufacture their own processors, ARM licenses these designs to a number of companies. Additional extensions can be added to the processor which can also be licen

Documented artifact:
STM R1, {R6-R10}  ; store R6-R10 at the address specified by R1 (R6 at R1, R7 at R1+4 and so on)
STM R2, {R3,R4}   ; non-consecutive registers can also be stored
STM R1!, {R6-R10} ; store as before, and update R1 to address after R10

**Expected:** ; read coprocessor 15’s C2/C0 register using opcode 0/0 and store the result in the general-purpose register R0
MRC p15, 0, r0, c2, c0, 0 ; save translation base register (TTBR) in r0
...
$ as program.s -o program.o
$ ld program.o -o program
...
STR Ra, [Rb, imm]
LDR Ra, [Rc, imm]
...
STR Ra, [Rb, Rc]
LDR Ra, [Rb, Rc]

### analysis: ARM (command 2)

ARM families and architectures (source): History: The Wikipedia article on arm seems interesting. Arm, previously Advanced RISC Machine, originally Acorn RISC Machine. Keil is a German software subsidiary of ARM. The first version of the architecture was introduced in 1985, starting from ARMv1 to the latest ARMv8-a. While Intel and AMD manufacture their own processors, ARM licenses these designs to a number of companies. Additional extensions can be added to the processor which can also be licen

Documented artifact:
LDR R3, [R0] ; R3 = *R0
STR R3, [R4] ; *R4 = R3;

**Expected:** ; read coprocessor 15’s C2/C0 register using opcode 0/0 and store the result in the general-purpose register R0
MRC p15, 0, r0, c2, c0, 0 ; save translation base register (TTBR) in r0
...
$ as program.s -o program.o
$ ld program.o -o program
...
STR Ra, [Rb, imm]
LDR Ra, [Rc, imm]
...
STR Ra, [Rb, Rc]
LDR Ra, [Rb, Rc]

### analysis: ARM (command 3)

ARM families and architectures (source): History: The Wikipedia article on arm seems interesting. Arm, previously Advanced RISC Machine, originally Acorn RISC Machine. Keil is a German software subsidiary of ARM. The first version of the architecture was introduced in 1985, starting from ARMv1 to the latest ARMv8-a. While Intel and AMD manufacture their own processors, ARM licenses these designs to a number of companies. Additional extensions can be added to the processor which can also be licen

Documented artifact:
LDR Ra, [Rb, Rc, ]
STR Ra, [Rb, Rc, ]
LDR.W R2, [R0,R3,LSL#2] ; example

**Expected:** ; read coprocessor 15’s C2/C0 register using opcode 0/0 and store the result in the general-purpose register R0
MRC p15, 0, r0, c2, c0, 0 ; save translation base register (TTBR) in r0
...
$ as program.s -o program.o
$ ld program.o -o program
...
STR Ra, [Rb, imm]
LDR Ra, [Rc, imm]
...
STR Ra, [Rb, Rc]
LDR Ra, [Rb, Rc]

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `books/pre.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/books/pre.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
