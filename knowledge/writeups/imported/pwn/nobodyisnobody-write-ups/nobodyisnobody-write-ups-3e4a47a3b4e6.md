# leak libc value bit by bit (we assume that firt 5 bits are zeroes (which is the case for main arena address)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F4A3083C0EAF510`
> Repository: nobodyisnobody/write-ups
> Original path: 0CTF.TCTF.2022/pwn/ezvm/README.md
> Source: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/0CTF.TCTF.2022/pwn/ezvm/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** 0 CTF.TCTF.2022
**Difficulty:** 

## Description

was a pwn challenge from 0CTF/TCTF 2022 edition. it was a virtual machine escape challenge. The cpu implemented is what is called a stack machine in computer science --> https://en.wikipedia.org/wiki/Stack_machine is has some internal registers too, mainly an instruction pointer, a stack pointer, and 4 general registers that can be transferred on stack via push / pop style instructions. Let's have a look at main function: Nothing much happens here as you can see, after some setup, an input is read from user, and the program keep calling the run_vm function until the user does not input "bye bye", in this case the program will return Let's have a look to run_vm function (offset 0x228E) So thi

## Concept

was a pwn challenge from 0CTF/TCTF 2022 edition. it was a virtual machine escape challenge. The cpu implemented is what is called a stack machine in computer science --> https://en.wikipedia.org/wiki/Stack_machine is has some internal registers too, mainly an instruction pointer, a stack pointer, and 4 general registers that can be transferred on stack via push / pop style instructions. Let's have a look at main function: Nothing much happens here as you can see, after some setup, an input is read from user, and the program keep calling the run_vm function until the user does not input "bye bye", in this case the program will return Let's have a look to run_vm function (offset 0x228E) So thi

## Objective

Reproduce the documented solution for leak libc value bit by bit (we assume that firt 5 bits are zeroes (which is the case for main arena address) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- EZVM
- EZVM (command 2)

## Tools

python, pwntools

## Phases

### analysis: EZVM

was a pwn challenge from 0CTF/TCTF 2022 edition. it was a virtual machine escape challenge. The cpu implemented is what is called a stack machine in computer science --> https://en.wikipedia.org/wiki/Stack_machine is has some internal registers too, mainly an instruction pointer, a stack pointer, and 4 general registers that can be transferred on stack via push / pop style instructions. Let's have a look at main function: Nothing much happens here as you can see, after some setup, an input is re

Documented artifact:
Here is the opcode reverse:

the `memory_size_5060` var, is the requested data memory size, 0x2000000000030000 for example.

so the result of all this is that we have an oob write with this opcode, because the real allocated size for data memory was (0x30000<<3)  , and `v7` the offset where we will write is compared to not be bigger than 0x2000000000030000,

so we can write a lot further than the data memory chunk's end...

**So we have an oob write..**

Also if we ask for a data memory size bigger than 0x21000 (the heap size), it will be allocated by `malloc` via `mmap`, just before the `libc` in memory.

So with our oob write we can write anywhere in `libc` for example..

**Here is a quick explanation of different opcodes, r0-3 are the 4 internal registers:**

**Expected:** return Let's have a look to run_vm function (offset 0x228E) So this function does: ask for desired code memory size (maximum size 0x200), and allocate this memory.

### analysis: EZVM (command 2)

was a pwn challenge from 0CTF/TCTF 2022 edition. it was a virtual machine escape challenge. The cpu implemented is what is called a stack machine in computer science --> https://en.wikipedia.org/wiki/Stack_machine is has some internal registers too, mainly an instruction pointer, a stack pointer, and 4 general registers that can be transferred on stack via push / pop style instructions. Let's have a look at main function: Nothing much happens here as you can see, after some setup, an input is re

Documented artifact:
All the logical and arithmetic operations operates on two last values on stack, that are removed from stack, the result is pushed on stack..

that's how stack machines live their life...

**So What's the plan ?**

Well with the oob opcode , we can write after the data memory.. but we need a libc address leak to make it usefull..

and there are no opcodes that permit us to write something...

**so how to leak???**

well, we can see that if an unknown opcode is given, a message is printed:

we can abuse this to leak a value, for example:

we logical `AND` this value with the bit we want to leak, and if it result zero we can jump to exit, then we put an unknow opcode after the conditionnal jump that will be executed if the jump does not occurs, and will print the "what???" string..

Like this we can leak bits value one by one..

**so what to leak ???**

well, if we do two rounds with correct sizes (0x800 for data mem) ,  libc will leave us a `main_arena` address on

**Expected:** return Let's have a look to run_vm function (offset 0x228E) So this function does: ask for desired code memory size (maximum size 0x200), and allocate this memory.

## Source

- Repository: `nobodyisnobody/write-ups`
- Path: `0CTF.TCTF.2022/pwn/ezvm/README.md`
- Commit: `b9cec85168dd73a9e9329b44420024c64f48b8c1`
- URL: https://github.com/nobodyisnobody/write-ups/blob/b9cec85168dd73a9e9329b44420024c64f48b8c1/0CTF.TCTF.2022/pwn/ezvm/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
