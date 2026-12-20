# Hexagon reversing challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7DF42D992BF70FC`
> Repository: google/google-ctf
> Original path: 2021/quals/rev-hexagon/src/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/rev-hexagon/src/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2021
**Difficulty:** 

## Description

A beginner's reverse engineering challenge in Qualcomm's Hexagon architecture.

## Concept

A beginner's reverse engineering challenge in Qualcomm's Hexagon architecture.

## Objective

Hexagon DSPs have unique properties: 1. Scale: CPU supports more than 2000 distinct instructions. 2. Multi-threading: with four execution slots, this CPU is inherently multi-threaded. Instructions are groups in packets, where each packet has up to four instructions that run in parallel. 3. Data dependencies: instructions in a given packet can reference data produced by other instructions in the same packet. This ".new" register semantics is unique to this variable length instruction CPU. 4. Branch semantics: a packet can have up to two branch instructions. There are many branch types: direct vs indirect, conditional vs unconditional and jump vs call. Only a single branch may be taken at the

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to check the solution
- How to check the solution (command 2)
- How to re-flag
- How to re-flag (command 2)

## Tools

strings, git, docker, z3

## Phases

### exploitation: How to check the solution

Build the latest qemu repository: Echo the flag to the challenge binary. It should print 'Congratulations!':

```bash
git clone https://github.com/qemu/qemu
cd qemu ; mkdir build; cd build
../configure --target-list=hexagon-linux-user
make
```

### exploitation: How to check the solution (command 2)

Build the latest qemu repository: Echo the flag to the challenge binary. It should print 'Congratulations!':

```bash
echo IDigVLIW | ${qemu6-repo}/build/hexagon-linux-user/qemu-hexagon challenge
Hi!
Congratulations!
```

### flag_recovery: How to re-flag

Update FLAG in bn_solution.py. Run bn_solution challenge -r to get the target ciphertext: Copy the last bytes to main.s, and rebuild using make -C . The build process runs in Docker, and uses debian-hexagon-cross image that has clang with hexagon cross compilation support. Check the solution using bn_solution.py challenge -s: Note, bn_solution.py requires a working Binary Ninja license, and depends on Binary Ninja API.

```bash
./bn_solution.py  challenge -r
...
[IF_8 = False,
 arg2#0 = 6,
 R0#3 = 2830545833,
 temp211#1 = 0,
 R0_2#1 = 0,
 R0_1#4 = 3767547354,
 R0_1#5 = 3767547354,
 temp90#1 = 0,
 temp211#3 = 0,
 temp0_1#4 = 3767547354,
 arg1#0 = 1464421462,
 temp0#3 = 2830545833,
 IF_2 = False]
target:
.byte 0x28 ^ 0x97
.byte 0x29 ^ 0xbf
.byte 0x2a ^ 0x80
.byte 0x2b ^ 0x6d
.byte 0x2c ^ 0x3d
.byte 0x2d ^ 0xe
.byte 0x2e ^ 0x45
```

### flag_recovery: How to re-flag (command 2)

Update FLAG in bn_solution.py. Run bn_solution challenge -r to get the target ciphertext: Copy the last bytes to main.s, and rebuild using make -C . The build process runs in Docker, and uses debian-hexagon-cross image that has clang with hexagon cross compilation support. Check the solution using bn_solution.py challenge -s: Note, bn_solution.py requires a working Binary Ninja license, and depends on Binary Ninja API.

```bash
./bn_solution.py  challenge -s
...
[IF_8 = False,
 arg2#0 = 6,
 R0#3 = 2830545833,
 temp211#1 = 0,
 R0_2#1 = 0,
 R0_1#4 = 3767547354,
 R0_1#5 = 3767547354,
 temp90#1 = 0,
 temp211#3 = 0,
 temp0_1#4 = 3767547354,
 arg1#0 = 1464421462,
 temp0#3 = 2830545833,
 IF_2 = False]
Solve completed successfully!
```

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/rev-hexagon/src/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/rev-hexagon/src/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
