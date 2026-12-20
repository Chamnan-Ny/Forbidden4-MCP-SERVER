# rev

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8530663BE8F5787B`
> Repository: jesusgavancho/obsidian
> Original path: notes/rev.md
> Source: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/notes/rev.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Constraint solving: babymix - DiceCTF 2021 Run of the Mill - Dragon CTF 2021 Reverse engineering VM-based obfuscation: Rasm - K3RN3LCTF 2021 Recurso - K3RN3LCTF 2021

## Concept

Binary Loaders Dynamic Instrumentation Dynamic Taint Analysis

## Objective

Reproduce the documented solution for rev and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Basics
- ARM assembly
- Addressing modes
- C

## Tools

python, gdb, checksec, objdump, strings, file, ghidra, ida, radare2, ltrace, strace

## Phases

### analysis: Basics

Translation process: We often have multiple high-level source files to compile into a single program, so we first compile each file into an object file and then we link them using a linker. To see the various steps in the compilation process, you can use certain flags in gcc. To see the preprocessor stage: gcc -E main.c To see the assembly stage: gcc -s main.c To see the object stage: gcc -c main.c When you compile a C file into an object file, the object file you get has machine-level executabl

```bash
readelf --relocs main.o
```

### analysis: ARM assembly

Compile ARM assembly using this:

**Expected:** aarch64-linux-gnu-gcc -static -c chall_1.S

### analysis: Addressing modes

1. Immediate 2. Direct 3. Register direct 4. Register indirect 5. Pre-indexed Loads R0 with the word pointed at by R1+4. 6. Pre-indexed with write-back Loads R0 with the word pointed at by R1+4. Then updates the pointer by adding 4 to R1. 7. Post-indexed Loads R0 with the word pointed at by R1. Then updates the pointer by adding 4 to R1.

**Expected:** MOV R0, #0x0C
MOV R0, #12
...
LDR R0, MEM
...
MOV R0, R1
...
LDR R0, [R1]
...
LDR R0, [R1, #4]
...
LDR R0, [R1, #4]!
...
LDR R0, [R1], #4

### analysis: C

32-bit compilation: Signedness: Make sure to use %u format specifier for unsigned data-types. The CPU does not care about signed and unsigned representations. We can see the difference while shifting integers and overflows. The conditional opcodes help differentiate in signedness. Datatypes: For uint_ related datatypes you need to #include

**Expected:** $ sudo apt install gcc-multilib
$ gcc -m32 test.c -o test

### analysis: Code coverage

Download and run DynamoRIO on your binary: Install Dragon Dance: You will need to follow build instructions from the README since the last release is not compatible with the latest version of Ghidra.

```bash
./drrun -t drcov -dump_text -- ~/Desktop/ctf/dragon21/runofthemill
```

## Source

- Repository: `jesusgavancho/obsidian`
- Path: `notes/rev.md`
- Commit: `74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc`
- URL: https://github.com/jesusgavancho/obsidian/blob/74b027cff8d3e1b8cc448ba8fbb89b87b24f6dfc/notes/rev.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
