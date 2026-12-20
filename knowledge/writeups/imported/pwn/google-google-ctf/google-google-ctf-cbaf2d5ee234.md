# multiarch

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E3FC4C2A9A8C5B96`
> Repository: google/google-ctf
> Original path: 2025/quals/pwn-multiarch-2/challenge/src/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/pwn-multiarch-2/challenge/src/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** 2025
**Difficulty:** 

## Description

32-bit width 4 gp regs flags (ZF) pc stack pointer privilege level - always 1 virtual address space: 0x1000 - 0x2000 - r|x, code 0x2000 - 0x3000 - r, data 0x8000 - 0x9000 - r|w, stack maybe can map in more memory? System calls: read from stdin write to stdout prng seed prng get byte print flag env var could have a fault concept that would let players dump the state of the vm to make debugging easier? try to write to mem you dont have privs for execute an invalid opcode privileged syscall with insufficient privilege

## Concept

32-bit width 4 gp regs flags (ZF) pc stack pointer privilege level - always 1 virtual address space: 0x1000 - 0x2000 - r|x, code 0x2000 - 0x3000 - r, data 0x8000 - 0x9000 - r|w, stack maybe can map in more memory? System calls: read from stdin write to stdout prng seed prng get byte print flag env var could have a fault concept that would let players dump the state of the vm to make debugging easier? try to write to mem you dont have privs for execute an invalid opcode privileged syscall with insufficient privilege

## Objective

Reproduce the documented solution for multiarch and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Arch 1 - Custom Stack-based VM
- Arch 2 - Custom Register-based VM
- Potential bugs

## Tools

python, strings, file

## Phases

### analysis: Arch 1 - Custom Stack-based VM

fixed width RISC instruction set 5 byte instruction width

Documented artifact:
LDB [imm8]  - load byte, sp+1
LDW [imm16] - load word, sp+2
LDD [imm32] - load dword, sp+4
LDP [m32]   - load dword at pointer, sp+4
POP - move the stack pointer back 4 bytes

ADD - add the top 2 things on the stack, push the result
SUB - subtract ^^
XOR - xor ^^

JMP [addr] - branch to the addr
CALL [addr] - save the return addr to the stack
    this needs some thinking, how does the
    maybe just need a base pointer concept to have sliding stack frames

CMP - check the top 2 things on the stack, set flags
JEQ - jmp if they are equal

SYS - top stack element is the number, and then args if needed
HLT     - end program

### analysis: Arch 2 - Custom Register-based VM

variable width CISC instruction set need instruction encoding bits representing the width and types of the parameters (dst, src)

Documented artifact:
# dst can only be a gp register
MOV [r32, r32]
MOV [r32, imm32]
MOV [m32, r32]   - write contents of reg to mem addr
MOV [m32, imm32] - write imm to mem addr
# can do any mix of r/m/imm in src or dst

PUSH [r32]
PUSH [imm32]
POP [r32]

ADD [r32, r32]
ADD [r32, imm8]
ADD [r32, imm16]
ADD [r32, imm32]
SUB ...
XOR ...
MUL ... - result is stored in A:B

CALL [addr] - push the next insn addr to the stack and then jmp to the addr
RET [sz]    - reclaim $sz stack dwords before popping into $pc

CMP [r32, r32]
CMP [r32, imm]

JE - zf==1
JG - of==1

SYS - number in A, args in B,C,D
HLT     - end program

### analysis: Potential bugs

call/ret stuff, if you mix up stack and reg based, could maybe confuse the return? idk how exploitable that is can do some safety stuff that is skipped by doing a mix of stack ldb insns and then a reg call or something this is no different then push'ing + ret'ing can make it so that the [R] mov instructions only work on gp registers privileged instructions that expose more dangerous functionality, and missing checks on the gating of those? could be something like the reg syscall handler properly

**Expected:** [S] ldb 1
[S] ldb 2
[S] ldb 3
[S] ldb 4
[S] pop  - actually dont need this i dont think
[R] ret

## Source

- Repository: `google/google-ctf`
- Path: `2025/quals/pwn-multiarch-2/challenge/src/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2025/quals/pwn-multiarch-2/challenge/src/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
