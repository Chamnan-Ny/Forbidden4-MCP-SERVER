# Not Beginner's Stack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2E83A93BF6306158`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/zer0pts/2021/pwn/not_beginners_stack/FOR_BEGINNERS.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/zer0pts/2021/pwn/not_beginners_stack/FOR_BEGINNERS.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Ctfs
**Difficulty:** 

## Description

In this challenge, the program defines own call/ret instructions. Since we don't have the return address on the stack, the attacker can't abuse stack overflow to overwrite the return address :)

## Concept

In this challenge, the program defines own call/ret instructions. Since we don't have the return address on the stack, the attacker can't abuse stack overflow to overwrite the return address :)

## Objective

Reproduce the documented solution for Not Beginner's Stack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Introduction to Stack
- 1. Introduction to Stack (command 2)
- 1. Introduction to Stack (command 3)
- 2. Introduction to Stack Buffer Overflow

## Phases

### analysis: 1. Introduction to Stack

Do you understand what a stack frame is? Let's trace the following code and see what happens on the stack. Before calling the function, the initial stack looks like (a) in the figure below. After call instruction runs, the return address is pushed onto the stack top like (b). The return address is the address of the next instruction after the caller. This time, the address of mov edx, eax instruction is pushed onto the stack. The function creates a stack frame at [2] and [3]. First, it saves the

Documented artifact:
call function  ; [1]
mov edx, eax
...

function:
push rbp       ; [2]
mov rbp, rsp   ; [3]
sub rsp, 0x10  ; [3]
lea rdi, [rbp-0x10]
call gets
leave          ; [4]
ret            ; [5]

**Expected:** return address is pushed onto the stack top like (b).

### analysis: 1. Introduction to Stack (command 2)

Do you understand what a stack frame is? Let's trace the following code and see what happens on the stack. Before calling the function, the initial stack looks like (a) in the figure below. After call instruction runs, the return address is pushed onto the stack top like (b). The return address is the address of the next instruction after the caller. This time, the address of mov edx, eax instruction is pushed onto the stack. The function creates a stack frame at [2] and [3]. First, it saves the

Documented artifact:
|          |       |          |       |          |       |          |
+----------+       +----------+       +----------+       +rsp-------+
|          |       |          |       |          |       |  local   |
|          |       |          |       |          |       | variables|
+----------+       +----------+       +rsp-------+       +rbp-------+
|          |       |          |       | saved bp |       | saved bp |
+----------+  [1]  +rsp-------+  [2]  +----------+  [3]  +----------+
|   ....   | ----> | ret addr | ----> | ret addr | ----> | ret addr |
+rsp-------+       +----------+       +----------+       +----------+
|   ....   |       |   ....   |       |   ....   |       |   ....   |
    (a)                (b)                (c)                (d)

**Expected:** return address is pushed onto the stack top like (b).

### analysis: 1. Introduction to Stack (command 3)

Do you understand what a stack frame is? Let's trace the following code and see what happens on the stack. Before calling the function, the initial stack looks like (a) in the figure below. After call instruction runs, the return address is pushed onto the stack top like (b). The return address is the address of the next instruction after the caller. This time, the address of mov edx, eax instruction is pushed onto the stack. The function creates a stack frame at [2] and [3]. First, it saves the

Documented artifact:
|          |       |          |       |          |
+rsp-------+       +----------+       +----------+
|  local   |       |          |       |          |
| variables|       |          |       |          |
+rbp-------+       +----------+       +----------+
| saved bp |       |          |       |          |
+----------+  [4]  +rsp-------+  [5]  +----------+
| ret addr | ----> | ret addr | ----> |          |
+----------+       +----------+       +rsp-------+
|   ....   |       |   ....   |       |   ....   |
    (d)                (e)                (f)

**Expected:** return address is pushed onto the stack top like (b).

### analysis: 2. Introduction to Stack Buffer Overflow

If buffer overflow happens, the saved base pointer and the return address will be overwritten like the figure below. Pwners abuse this vulnerability to control RIP to wherever they want to jump.

Documented artifact:
|          |            |          |
+rsp-------+            +rsp-------+
|  local   |            | AAAAAAAA |
| variables|            | AAAAAAAA |
+rbp-------+            +rbp-------+
| saved bp |   buffer   | AAAAAAAA |
+----------+  overflow  +----------+
| ret addr | ---------> | BBBBBBBB |
+----------+            +----------+
|   ....   |            |   ....   |

**Expected:** return address will be overwritten like the figure below.

### analysis: 3. Design of This Challenge

In this challenge, the program defines own call/ret instructions. Since we don't have the return address on the stack, the attacker can't abuse stack overflow to overwrite the return address :)

Documented artifact:
%macro call 1
;; __stack_shadow[__stack_depth++] = return_address;
  mov ecx, [__stack_depth]
  mov qword [__stack_shadow + rcx * 8], %%return_address
  inc dword [__stack_depth]
;; goto function
  jmp %1
  %%return_address:
%endmacro

%macro ret 0
;; goto __stack_shadow[--__stack_depth];
  dec dword [__stack_depth]
  mov ecx, [__stack_depth]
  jmp qword [__stack_shadow + rcx * 8]
%endmacro

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/zer0pts/2021/pwn/not_beginners_stack/FOR_BEGINNERS.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/zer0pts/2021/pwn/not_beginners_stack/FOR_BEGINNERS.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
