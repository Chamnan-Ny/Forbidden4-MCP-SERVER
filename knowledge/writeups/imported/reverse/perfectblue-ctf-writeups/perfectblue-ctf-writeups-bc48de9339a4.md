# Veighty Machinery

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A3156D76F4E6B876`
> Repository: perfectblue/ctf-writeups
> Original path: 2021/faustctf-2021/veighty-machinery/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/faustctf-2021/veighty-machinery/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** 2021
**Difficulty:** 

## Description

After reverse engineering the service, we find that the bytecode language is a stack-based machine with immediates and strings. The vm_context structure used by the service is shown below: There are 0x20 opcodes in the language. These are:

## Concept

Both string pointers and immediates are stored on the stack. However, pointers are tagged with (1 << 63) to differentiate them from immediates, and every opcode correctly checks whether the operation is acting upon immediates or pointers. I could not find a type confusion vulnerability here. The vulnerability I found (and the intended one) is in swap2_stack. This opcode swaps the topmost two values on the stack, regardless of whether it's an immediate or pointer. However, it fails to check that there are two or more values on the stack - it only checks that there are 1 or more values. This vulnerability allows us to swap the top-most stack value with the stack pointer, which is right before

## Objective

Reproduce the documented solution for Veighty Machinery and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reverse Engineering
- Reverse Engineering (command 2)
- Exploitation

## Tools

strings

## Phases

### analysis: Reverse Engineering

After reverse engineering the service, we find that the bytecode language is a stack-based machine with immediates and strings. The vm_context structure used by the service is shown below: There are 0x20 opcodes in the language. These are:

```c
struct vm_context
{
  __int64 _ip;
  __int64 _sp;
  __int64 stack[0x1000];
  char code[0x1000];
  int flags;
  int code_length;
};
```

**Expected:** shown below: There are 0x20 opcodes in the language.

### analysis: Reverse Engineering (command 2)

After reverse engineering the service, we find that the bytecode language is a stack-based machine with immediates and strings. The vm_context structure used by the service is shown below: There are 0x20 opcodes in the language. These are:

Documented artifact:
nop
push_mem
pop_mem
push_input
add2_stack
sub2_stack
multiply_stack
divide2_stack
modulus2_stack
snprintf_imm
branch
cmp_geq
cmp_leq
cmp_neq
branch_zero
branch_notzero
inc
dec
multiple_by_2
rshift_1
duplicate_top_stack
swap2_stack
alloc_buf_push_ptr_stack
free_buffer
fgets_malloc_push_ptr_stack
concat_strings
free_push_length
atoi_free_stack
do_strcmp
strstr_stack
fopen_write_stack
fread_malloc_stack

**Expected:** shown below: There are 0x20 opcodes in the language.

### exploitation: Exploitation

Using the vulnerability, we can point the stack anywhere relative to the vm_context struct, which exists on the heap. Additionally, the opcodes do not check that the stack pointer points out of range (> 0x1000), but instead checks equivalence to 0x1000. This allows us to use all opcodes even when the stack pointer is out of range. With the push and pop operations, we effectively get arbitrary read and write on the heap. We can leak a libc pointer through large bins or unsorted bins, and obtain a

Documented artifact:
========================== 
vm_context
========================== 
A - 0x10 sized chunk
========================== 
B - 0x500 sized chunk
========================== 
C - 0x10 sized chunk
==========================
Top
==========================

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2021/faustctf-2021/veighty-machinery/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2021/faustctf-2021/veighty-machinery/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
