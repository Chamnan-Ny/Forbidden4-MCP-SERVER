---
id: challenge-rev-d004c3
name: rev
description: Constraint solving: babymix - DiceCTF 2021 Run of the Mill - Dragon CTF 2021 Reverse engineering VM-based obfuscation: Rasm - K3RN3LCTF 2021 Recurso - K3RN3LCTF 2021
category: reverse
triggers: [rev, decompilation, unknown]
tools: [python, gdb, checksec, objdump, strings, file, ida, radare2, ltrace, strace]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-obsidian-2546c3d4a9e3
source_type: challenge
version: 1.0.0
level: technique
depends_on: [reverse-category-overview]
references: [skill:reverse-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [ghidra]
---
# rev

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-obsidian-2546c3d4a9e3.json` (`TECH-8530663BE8F5787B`)
**Source validation:** `imported`

## When to use

- rev
- decompilation
- Unknown

## Steps

### 1. Basics

Translation process: We often have multiple high-level source files to compile into a single program, so we first compile each file into an object file and then we link them using a linker. To see the various steps in the compilation process, you can use certain flags in gcc. To see the preprocessor stage: gcc -E main.c To see the assembly stage: gcc -s main.c To see the object stage: gcc -c main.c When you compile a C file into an object file, the object file you get has machine-level executabl

```bash
readelf --relocs main.o
```

### 2. ARM assembly

Compile ARM assembly using this:

**Expected:** aarch64-linux-gnu-gcc -static -c chall_1.S

### 3. Addressing modes

1. Immediate 2. Direct 3. Register direct 4. Register indirect 5. Pre-indexed Loads R0 with the word pointed at by R1+4. 6. Pre-indexed with write-back Loads R0 with the word pointed at by R1+4. Then updates the pointer by adding 4 to R1. 7. Post-indexed Loads R0 with the word pointed at by R1. Then updates the pointer by adding 4 to R1.

**Expected:** MOV R0, #0x0C MOV R0, #12 ... LDR R0, MEM ... MOV R0, R1 ... LDR R0, [R1] ... LDR R0, [R1, #4] ... LDR R0, [R1, #4]! ... LDR R0, [R1], #4

### 4. C

32-bit compilation: Signedness: Make sure to use %u format specifier for unsigned data-types. The CPU does not care about signed and unsigned representations. We can see the difference while shifting integers and overflows. The conditional opcodes help differentiate in signedness. Datatypes: For uint_ related datatypes you need to #include

**Expected:** $ sudo apt install gcc-multilib $ gcc -m32 test.c -o test

### 5. Code coverage

Download and run DynamoRIO on your binary: Install Dragon Dance: You will need to follow build instructions from the README since the last release is not compatible with the latest version of Ghidra.

```bash
./drrun -t drcov -dump_text -- ~/Desktop/ctf/dragon21/runofthemill
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
