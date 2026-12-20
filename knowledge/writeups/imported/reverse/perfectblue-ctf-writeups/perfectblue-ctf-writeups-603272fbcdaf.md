# Halfpike

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A12EE48E963969B9`
> Repository: perfectblue/ctf-writeups
> Original path: 2019/csaw-ctf-2019-quals/halfpike-500/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/csaw-ctf-2019-quals/halfpike-500/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 2019
**Difficulty:** 

## Description

The 4004 is a 4-bit processor. All registers are 4 bits (so one hex digit). The accumulator is the only register hooked up to the ALU and is also 4 bits. Therefore basically all arithmetic and logical operations are done 4 bits at a time with carry.

## Concept

The 4004 is a 4-bit processor. All registers are 4 bits (so one hex digit). The accumulator is the only register hooked up to the ALU and is also 4 bits. Therefore basically all arithmetic and logical operations are done 4 bits at a time with carry.

## Objective

Reproduce the documented solution for Halfpike and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Bizarre addressing modes and "segmentation" of ROM and RAM
- ROM has 8-bit words, RAM has 4-bit words
- ROM has 8-bit words, RAM has 4-bit words (command 2)
- ROM has 8-bit words, RAM has 4-bit words (command 3)

## Tools

python, radare2

## Phases

### analysis: Bizarre addressing modes and "segmentation" of ROM and RAM

Since the largest operands we have are the 8-bit immediates and register pairs, how can we address the 12-bit address space we have available to us? For ROM, this is accomplished using a weird form of segmentation. Essentially, the highest 4 bits of the address is always the same as the highest 4 bits of the current instruction. The lower 8 bits are specified via register pair or immediate. For example, this code will load 8 bits from the ROM at address 0x712 into p0: RAM is even weirder. Essent

Documented artifact:
fim p0 0x03 ; load 8-bit immediate 3 to r0:r1
ld r1 ; load r1 (which is holding 3) to accumulator
dcl ; select bank 3 (based on accumulator)
fim p1 0x69 ; load 8-bit immediate 0x69 to p1
src p1 ; select RAM address r2:r3
rdm ; fetch word from RAM to accumulator
xch r5 ; exchange accumulator to r5

**Expected:** 00000000  2000               fim p0 0x0 ; load 8-bit immediate 0 to p0
00000002  5730               jms 0x730 ; far jump to 0x730
00000730  32                 fin p1 ; fetch 8 bits from ROM at [p0] to p1

### analysis: ROM has 8-bit words, RAM has 4-bit words

The ROM is addressed in terms of bytes; the RAM is addressed in terms of 4-bit nibbles. This means that RAM is laid out like this: With the ISA headache out of the way let's dive into the program. They provided us a Binary Ninja architecture plugin which is great. There were a few bugs with Python 3 support which I fixed. The program starts off by printing a welcome message then loading memory from ROM into each of the 8 RAM banks: After initializing it jumps to a coroutine vm_step, which essent

Documented artifact:
00: [high 4 bits of byte 0]
01: [low 4 bits of byte 0]
02: [high 4 bits of byte 1]
03: [low 4 bits of byte 1]
... and so on

### analysis: ROM has 8-bit words, RAM has 4-bit words (command 2)

The ROM is addressed in terms of bytes; the RAM is addressed in terms of 4-bit nibbles. This means that RAM is laid out like this: With the ISA headache out of the way let's dive into the program. They provided us a Binary Ninja architecture plugin which is great. There were a few bugs with Python 3 support which I fixed. The program starts off by printing a welcome message then loading memory from ROM into each of the 8 RAM banks: After initializing it jumps to a coroutine vm_step, which essent

Documented artifact:
00000000  40a9               jun 0xa9
000000a9  2000               fim p0 0x0  // 0x700 = "welcome"
000000ab  5739               jms printString

000000ad  d0                 ldm 0x0  // initialize VM 0
000000ae  fd                 dcl
000000af  2000               fim p0 0x0  // 400
000000b1  5480               jms copy32BytesBanks0-3
000000b3  2000               fim p0 0x0  // 600
000000b5  561c               jms copy3Bytes
000000b7  5640               jms read3Bytes

000000b9  d1                 ldm 0x1 // initialize VM 1
000000ba  fd                 dcl
000000bb  2020               fim p0 0x20
000000bd  5480               jms copy32BytesBanks0-3
000000bf  2003               fim p0 0x3
000000c1  561c               jms copy3Bytes
000000c3  5640               jms read3Bytes

... etc

00000101  d7                 ldm 0x7 // initialize VM 7
00000102  fd                 dcl
00000103  2060               fim p0 0x60
00000105  5580               jms 0x580
00000107  201

### analysis: ROM has 8-bit words, RAM has 4-bit words (command 3)

The ROM is addressed in terms of bytes; the RAM is addressed in terms of 4-bit nibbles. This means that RAM is laid out like this: With the ISA headache out of the way let's dive into the program. They provided us a Binary Ninja architecture plugin which is great. There were a few bugs with Python 3 support which I fixed. The program starts off by printing a welcome message then loading memory from ROM into each of the 8 RAM banks: After initializing it jumps to a coroutine vm_step, which essent

Documented artifact:
// Compare two nibbles and update control flags.
// 
// if ([0xa0+r10] != [0xa0 + r11]) {
//   if (r12 && ![9e])
//     [9d] = r12;
//   [9e] = 1;
// }
vm_op0_cmp

// Rotate a nibble left r11 times.
// [a0 + r10] = rol([a0 + r10], r11)
vm_op1_rol

// Copy 4 bits from the host to the guest.
// [0xa0 + r10] = [r11]
vm_op2_recv

// Xor a nibble by an immediate.
// [a0 + r10] ^= r11
vm_op3_xor

// Send 4 bits from the guest to the host.
// [r10] = [a0 + r11]
vm_op4_send

// Set IP=0.
// [9f] = 0
vm_op5_loop

// If [a0 + r10] != [a0 + r11], skip the next instruction.
// If [a0 + r10] != [a0 + r11]: [9f]++
vm_op6_skip

// Add immediate to nibble.
// [a0 + r10] += r11
vm_op7_add

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2019/csaw-ctf-2019-quals/halfpike-500/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2019/csaw-ctf-2019-quals/halfpike-500/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
