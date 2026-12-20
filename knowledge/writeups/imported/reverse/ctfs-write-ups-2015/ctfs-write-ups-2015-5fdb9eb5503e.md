# PlaidCTF CTF 2015: RAM

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F46EC046E3DA71E2`
> Repository: ctfs/write-ups-2015
> Original path: plaidctf-2015/pwnable/ram/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/pwnable/ram/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** PlaidCTF 2015
**Difficulty:** 

## Description

by geoff-addepar First, let's break down what the supplied python file does. Here is the first relevant section: The first line creates a buffer containing '\x00\x01\x02 ... \xFF'. The next loop reads pairs of bytes from the input, and swaps arbitrary bytes in the buffer based on the user input. Since stdin is user-controlled, this lets us create any arbitrary permutation of the bytes from 0 to 255. The next section of the file creates an executable file, writes an ELF header, dumps the permuted buffer into the ELF file, and executes it. There's one little thing to make things interesting: That's right, we're going to be writing ARM machine code. At this point the solution is obvious, all we

## Concept

by geoff-addepar First, let's break down what the supplied python file does. Here is the first relevant section: The first line creates a buffer containing '\x00\x01\x02 ... \xFF'. The next loop reads pairs of bytes from the input, and swaps arbitrary bytes in the buffer based on the user input. Since stdin is user-controlled, this lets us create any arbitrary permutation of the bytes from 0 to 255. The next section of the file creates an executable file, writes an ELF header, dumps the permuted buffer into the ELF file, and executes it. There's one little thing to make things interesting: That's right, we're going to be writing ARM machine code. At this point the solution is obvious, all we

## Objective

Reproduce the documented solution for PlaidCTF CTF 2015: RAM and recover the flag.

## Prerequisites

- Install: sudo apt-get install qemu-user libc6-armel-cross libc6-dev-armel-cross binutils-arm-linux-gnueabi gcc-arm-linux-gnueabi

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, objdump, file, radare2

## Phases

### analysis: Write-up

by geoff-addepar First, let's break down what the supplied python file does. Here is the first relevant section: The first line creates a buffer containing '\x00\x01\x02 ... \xFF'. The next loop reads pairs of bytes from the input, and swaps arbitrary bytes in the buffer based on the user input. Since stdin is user-controlled, this lets us create any arbitrary permutation of the bytes from 0 to 255. The next section of the file creates an executable file, writes an ELF header, dumps the permuted

```python
buf = map(chr, range(256))

while 1:
    a,b = map(ord, sys.stdin.read(2))
    if a == b:
        break
    buf[a], buf[b] = buf[b], buf[a]
```

**Expected:** sudo apt-get install qemu-user libc6-armel-cross libc6-dev-armel-cross binutils-arm-linux-gnueabi gcc-arm-linux-gnueabi

### analysis: Write-up (command 2)

by geoff-addepar First, let's break down what the supplied python file does. Here is the first relevant section: The first line creates a buffer containing '\x00\x01\x02 ... \xFF'. The next loop reads pairs of bytes from the input, and swaps arbitrary bytes in the buffer based on the user input. Since stdin is user-controlled, this lets us create any arbitrary permutation of the bytes from 0 to 255. The next section of the file creates an executable file, writes an ELF header, dumps the permuted

```python
elf += pack('<HHI', 2, 0x28, 1) # type=exec, machine=ARM, version=1
```

**Expected:** sudo apt-get install qemu-user libc6-armel-cross libc6-dev-armel-cross binutils-arm-linux-gnueabi gcc-arm-linux-gnueabi

### analysis: Write-up (command 3)

by geoff-addepar First, let's break down what the supplied python file does. Here is the first relevant section: The first line creates a buffer containing '\x00\x01\x02 ... \xFF'. The next loop reads pairs of bytes from the input, and swaps arbitrary bytes in the buffer based on the user input. Since stdin is user-controlled, this lets us create any arbitrary permutation of the bytes from 0 to 255. The next section of the file creates an executable file, writes an ELF header, dumps the permuted

Documented artifact:
.text
.globl _start
_start:
    mov %r7, $11
    ldr %r0, =msg
    mov %r1, $0
    mov %r2, $0
    svc 0
msg:
    .asciz "/bin/sh"

**Expected:** sudo apt-get install qemu-user libc6-armel-cross libc6-dev-armel-cross binutils-arm-linux-gnueabi gcc-arm-linux-gnueabi

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `plaidctf-2015/pwnable/ram/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/plaidctf-2015/pwnable/ram/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
