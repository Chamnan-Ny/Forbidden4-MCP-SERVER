# babySheep

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8A4C1CC0B58A1814`
> Repository: Social-Engineering-Experts/SEETF-2023-Public
> Original path: challs/pwn/babySheep/readme.md
> Source: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/babySheep/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** SEETF 2023 Public
**Difficulty:** 

## Description

TLDR: Overlapping stack -> UAF -> atexit hijack -> pointer guard bypass First, notice that the operations, Output, Update, Delete have an identical stack frame, in the same location in memory: Next, let's look at atexit(). Reading through the libc source, we see that atexit() stores the exit handlers is an array in a exit_function_list struct, which contains an array exit_function fns[32] of 32 exit functions. When atexit() has registered more than this number of exit functions, it creates a new exit_function_list struct with calloc (the structs form a linked list). We can trigger this behaviour by repeatedly calling delete(), which registers a new exit handler function every time we success

## Concept

TLDR: Overlapping stack -> UAF -> atexit hijack -> pointer guard bypass First, notice that the operations, Output, Update, Delete have an identical stack frame, in the same location in memory: Next, let's look at atexit(). Reading through the libc source, we see that atexit() stores the exit handlers is an array in a exit_function_list struct, which contains an array exit_function fns[32] of 32 exit functions. When atexit() has registered more than this number of exit functions, it creates a new exit_function_list struct with calloc (the structs form a linked list). We can trigger this behaviour by repeatedly calling delete(), which registers a new exit handler function every time we success

## Objective

Reproduce the documented solution for babySheep and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Phases

### exploitation: Solution

TLDR: Overlapping stack -> UAF -> atexit hijack -> pointer guard bypass First, notice that the operations, Output, Update, Delete have an identical stack frame, in the same location in memory: Next, let's look at atexit(). Reading through the libc source, we see that atexit() stores the exit handlers is an array in a exit_function_list struct, which contains an array exit_function fns[32] of 32 exit functions. When atexit() has registered more than this number of exit functions, it creates a new

```c
int idx;    // Stack[-0x20]
int buffer_size;   // Stack[-0x1c]
struct text *ptr;  // Stack[-0x18]
```

**Expected:** Output, Update, Delete have an identical stack frame, in the same location in memory: Next, let's look at atexit().

### exploitation: Solution (command 2)

TLDR: Overlapping stack -> UAF -> atexit hijack -> pointer guard bypass First, notice that the operations, Output, Update, Delete have an identical stack frame, in the same location in memory: Next, let's look at atexit(). Reading through the libc source, we see that atexit() stores the exit handlers is an array in a exit_function_list struct, which contains an array exit_function fns[32] of 32 exit functions. When atexit() has registered more than this number of exit functions, it creates a new

```c
# ifdef __ASSEMBLER__
#  define PTR_MANGLE(reg)	xor %fs:POINTER_GUARD, reg;	\
                            rol $2*LP_SIZE+1, reg
```

**Expected:** Output, Update, Delete have an identical stack frame, in the same location in memory: Next, let's look at atexit().

## Source

- Repository: `Social-Engineering-Experts/SEETF-2023-Public`
- Path: `challs/pwn/babySheep/readme.md`
- Commit: `2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1`
- URL: https://github.com/Social-Engineering-Experts/SEETF-2023-Public/blob/2588dd0358cb83c8e7c6eb63743c2fe90e35a5b1/challs/pwn/babySheep/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
