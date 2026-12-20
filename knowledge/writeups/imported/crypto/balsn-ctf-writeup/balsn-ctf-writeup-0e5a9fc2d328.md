# Google CTF 2021 Quals

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E54BB07B290F05D1`
> Repository: balsn/ctf_writeup
> Original path: 20210717-googlectf2021/README.md
> Source: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20210717-googlectf2021/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 20210717 Googlectf 2021
**Difficulty:** 

## Description

The file cpp.c is a c source code file with lots of macro, the goal is to define the macro FLAG_0 ~ FLAG_20 with correct characters to pass the flag check. The logic of flag checker and the execution flow are implemented by the macro, the abstract of each blocks of macro is as following: if INCLUDE_LEVEL == 0 //define FLAG define S 0 //define ROM bits //copy FLAG to ROM //define l, MA, _MA, LD, _LD for memory operation endif if INCLUDE_LEVEL > 12 //main logic of flag checker else if S != -1 include "cpp.c" endif if S != -1 include "cpp.c" endif endif if INCLUDE_LEVEL == 0 if S != -1 error "Failed to execute program" endif include int main() { printf("Key valid. Enjoy your program!\n"); print

## Concept

The file cpp.c is a c source code file with lots of macro, the goal is to define the macro FLAG_0 ~ FLAG_20 with correct characters to pass the flag check. The logic of flag checker and the execution flow are implemented by the macro, the abstract of each blocks of macro is as following: if INCLUDE_LEVEL == 0 //define FLAG define S 0 //define ROM bits //copy FLAG to ROM //define l, MA, _MA, LD, _LD for memory operation endif if INCLUDE_LEVEL > 12 //main logic of flag checker else if S != -1 include "cpp.c" endif if S != -1 include "cpp.c" endif endif if INCLUDE_LEVEL == 0 if S != -1 error "Failed to execute program" endif include int main() { printf("Key valid. Enjoy your program!\n"); print

## Objective

Reproduce the documented solution for Google CTF 2021 Quals and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- cpp
- cpp (command 2)
- cpp (command 3)

## Tools

python, pwntools, gdb, strings, file, foremost, git, pycryptodome, z3

## Phases

### analysis: cpp

The file cpp.c is a c source code file with lots of macro, the goal is to define the macro FLAG_0 ~ FLAG_20 with correct characters to pass the flag check. The logic of flag checker and the execution flow are implemented by the macro, the abstract of each blocks of macro is as following: if INCLUDE_LEVEL == 0 //define FLAG define S 0 //define ROM bits //copy FLAG to ROM //define l, MA, _MA, LD, _LD for memory operation endif if INCLUDE_LEVEL > 12 //main logic of flag checker else if S != -1 incl

Documented artifact:
The macro `__INCLUDE_LEVEL__` represents the depth of nesting `#include` and starts out at 0. The `cpp.c` recursivly include itself until the depth is greater than 12, then it start to execute the main logic of flag checker.

The `S` is used to indicate the program state of flag checker. If the flag is correct, we'll see the output, `Key valid. Enjoy your program!`.

The control flow of the flag checker is as following:

The $S_{i}$ represent the code block of `#if S == i`. There are only few types of operation in the flag checker:

- Jump to the next state and the number S of the destination state is not the current S + 1, such as $S_0$

**Expected:** - Set a variable to it's ones' complement, such as $S_1$
...
- Assign value to a variable, such as $S_2$
...
- Add operation, such as $S_3$

**Fallback:** if endif if INCLUDE_LEVEL == 0 if S != -1 error "Failed to execute program" endif include int main() { printf("Key valid.

### analysis: cpp (command 2)

The file cpp.c is a c source code file with lots of macro, the goal is to define the macro FLAG_0 ~ FLAG_20 with correct characters to pass the flag check. The logic of flag checker and the execution flow are implemented by the macro, the abstract of each blocks of macro is as following: if INCLUDE_LEVEL == 0 //define FLAG define S 0 //define ROM bits //copy FLAG to ROM //define l, MA, _MA, LD, _LD for memory operation endif if INCLUDE_LEVEL > 12 //main logic of flag checker else if S != -1 incl

Documented artifact:
- Branch, such as $S_7$
- Copy a value from variable to another, such as $S_{15}$
- And operation, such as $S_{16}$
- Read value from ROM, such as $S_{45}$

**Expected:** - Set a variable to it's ones' complement, such as $S_1$
...
- Assign value to a variable, such as $S_2$
...
- Add operation, such as $S_3$

**Fallback:** if endif if INCLUDE_LEVEL == 0 if S != -1 error "Failed to execute program" endif include int main() { printf("Key valid.

### analysis: cpp (command 3)

The file cpp.c is a c source code file with lots of macro, the goal is to define the macro FLAG_0 ~ FLAG_20 with correct characters to pass the flag check. The logic of flag checker and the execution flow are implemented by the macro, the abstract of each blocks of macro is as following: if INCLUDE_LEVEL == 0 //define FLAG define S 0 //define ROM bits //copy FLAG to ROM //define l, MA, _MA, LD, _LD for memory operation endif if INCLUDE_LEVEL > 12 //main logic of flag checker else if S != -1 incl

Documented artifact:
- Xor operation, such as $S_{46}$
- Or operation, such as $S_{52}$

The pseudo code of flag checker:

**Expected:** - Set a variable to it's ones' complement, such as $S_1$
...
- Assign value to a variable, such as $S_2$
...
- Add operation, such as $S_3$

**Fallback:** if endif if INCLUDE_LEVEL == 0 if S != -1 error "Failed to execute program" endif include int main() { printf("Key valid.

## Source

- Repository: `balsn/ctf_writeup`
- Path: `20210717-googlectf2021/README.md`
- Commit: `f9d99dc0f446376cb8a4882d09d80a37c8fa79cf`
- URL: https://github.com/balsn/ctf_writeup/blob/f9d99dc0f446376cb8a4882d09d80a37c8fa79cf/20210717-googlectf2021/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
