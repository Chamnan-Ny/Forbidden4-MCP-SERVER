# 9447 CTF 2015: The real flag finder

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5F9679898609EA5`
> Repository: ctfs/write-ups-2015
> Original path: 9447-ctf-2015/reversing/the-real-flag-finder/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/9447-ctf-2015/reversing/the-real-flag-finder/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** 9447 CTF 2015
**Difficulty:** 

## Description

by polym Keywords: xor x86-64 anti-debug input=flag We are given a x86-64 Binary for Linux: Running the binary: First, we list all functions using radare2: We see our main at address 0x0040063e and two other functions. Displaying the graph for our main with VV @ main shows us several calls to memcmp, puts, printf and strcpy: We also can see a xor at address 0x00400787 with two different operands, hinting at the use of xor-encryption. Our last result when running the binary was ''Try again'', which is printed in node 0x400751. Instead of landing in this node, we want to our program to step into the node 0x400732, which depends on the memcmp call at address 0x00400729. Setting a breakpoint at

## Concept

by polym Keywords: xor x86-64 anti-debug input=flag We are given a x86-64 Binary for Linux: Running the binary: First, we list all functions using radare2: We see our main at address 0x0040063e and two other functions. Displaying the graph for our main with VV @ main shows us several calls to memcmp, puts, printf and strcpy: We also can see a xor at address 0x00400787 with two different operands, hinting at the use of xor-encryption. Our last result when running the binary was ''Try again'', which is printed in node 0x400751. Instead of landing in this node, we want to our program to step into the node 0x400732, which depends on the memcmp call at address 0x00400729. Setting a breakpoint at

## Objective

Reproduce the documented solution for 9447 CTF 2015: The real flag finder and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

gdb, file, ida, radare2

## Phases

### analysis: Write-up

by polym Keywords: xor x86-64 anti-debug input=flag We are given a x86-64 Binary for Linux: Running the binary: First, we list all functions using radare2: We see our main at address 0x0040063e and two other functions. Displaying the graph for our main with VV @ main shows us several calls to memcmp, puts, printf and strcpy: We also can see a xor at address 0x00400787 with two different operands, hinting at the use of xor-encryption. Our last result when running the binary was ''Try again'', whi

```bash
flagFinderRedux-e72e7ac9b16b8f40acd337069f94d524: ELF 64-bit LSB  executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=8c0c9c0d5c39ff0cc1954fa8682288b6169b8fff, stripped
```

**Expected:** We see our main at address 0x0040063e and two other functions.

### analysis: Write-up (command 2)

by polym Keywords: xor x86-64 anti-debug input=flag We are given a x86-64 Binary for Linux: Running the binary: First, we list all functions using radare2: We see our main at address 0x0040063e and two other functions. Displaying the graph for our main with VV @ main shows us several calls to memcmp, puts, printf and strcpy: We also can see a xor at address 0x00400787 with two different operands, hinting at the use of xor-encryption. Our last result when running the binary was ''Try again'', whi

```bash
./flagFinderRedux-e72e7ac9b16b8f40acd337069f94d524
Usage: ./flagFinderRedux-e72e7ac9b16b8f40acd337069f94d524 
./flagFinderRedux-e72e7ac9b16b8f40acd337069f94d524 password
Try again
```

**Expected:** We see our main at address 0x0040063e and two other functions.

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `9447-ctf-2015/reversing/the-real-flag-finder/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/9447-ctf-2015/reversing/the-real-flag-finder/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
