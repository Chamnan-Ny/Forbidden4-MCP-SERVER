# Holmium

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD76FCDB6FCEB97B`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/plaid-ctf-2022/holmium/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/plaid-ctf-2022/holmium/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** 2022
**Difficulty:** 

## Description

Public 2022 write-up for Holmium.

## Concept

Reproduce the documented solution for Holmium and recover the flag.

## Objective

Reproduce the documented solution for Holmium and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, pwntools, file, docker

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
./holmium c main.hvm
gcc -no-pie -pthread -o main main.c
echo "Running..."
./main
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
High-order Virtual Machine (0.1.23)
==========================

To run a file, interpreted:

  hvm r file.hvm

To run a file in debug mode:

  hvm d file.hvm

To compile a file to C:

  hvm c file.hvm [--single-thread]

This is a PROTOTYPE. Report bugs on https://github.com/Kindelia/HVM/issues!

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
- #define HEAP_SIZE (8 * U64_PER_GB * sizeof(u64))
+ #define HEAP_SIZE (8 * U64_PER_MB * sizeof(u64))

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
- #define DP0 (0x0) // points to the dup node that binds this variable (left side)
- #define DP1 (0x1) // points to the dup node that binds this variable (right side)
- #define VAR (0x2) // points to the λ that binds this variable
- #define ARG (0x3) // points to the occurrence of a bound variable a linear argument
- #define ERA (0x4) // signals that a binder doesn't use its bound variable
- #define LAM (0x5) // arity = 2
- #define APP (0x6) // arity = 2
- #define PAR (0x7) // arity = 2 // TODO: rename to SUP
- #define CTR (0x8) // arity = user defined
- #define CAL (0x9) // arity = user defined
- #define OP2 (0xA) // arity = 2
- #define U32 (0xB) // arity = 0 (unboxed)
- #define F32 (0xC) // arity = 0 (unboxed)
- #define NIL (0xF) // not used
+ #define U32 (0x0) // arity = 0 (unboxed)
+ #define F32 (0x1) // arity = 0 (unboxed)
+ #define LAM (0x2) // arity = 2
+ #define APP (0x3) // arity = 2
+ #define OP2 (0x4) // arity = 2
+ #define PAR (0x5) // arity = 2 // TODO: rename to SUP
+ #define CTR (0x6) // arity = user defined
+ #define CAL (0x7) // arity = user defined
+ #define ERA (0xA) // signals that a binder doesn't use its bound variable
+ #define ARG (0xB) // points to the occu

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
u64 alloc(Worker* mem, u64 size) {
  if (UNLIKELY(size == 0)) {
    return 0;
  } else {
    u64 reuse = stk_pop(&mem->free[size]);
    if (reuse != -1) {
      return reuse;
    }
    u64 loc = mem->size;
    mem->size += size;
+   assert(mem->size tid * MEM_SPACE + loc;
    //return __atomic_fetch_add(&mem->nodes->size, size, __ATOMIC_RELAXED);
  }
}

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
One character correspond to 16 bits
TAeeeeeeVVVVVVVV
T: tag (opcode)
A: arity (# of child nodes)
e: ext (function ID, linked variable location, etc.)
V: val (32-bit)

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/plaid-ctf-2022/holmium/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/plaid-ctf-2022/holmium/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
