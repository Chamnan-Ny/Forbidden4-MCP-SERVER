# local-target

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E441F41DE5005784`
> Repository: CUCTF/ctf-writeups
> Original path: picoctf/pwn/local-target/README.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/pwn/local-target/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** picoCTF
**Difficulty:** 

## Description

local-target is a classic "smashing the stack" vulnerability that involves overflowing a stack buffer to overwrite a local variable.

## Concept

The vulnerability in the code is at line 15, where gets() is called on the input buffer. This is a classic stack buffer overflow vulnerability CWE-121 num is declared at the beginning of the main function on line 11 right under the input buffer: Since num is declared directly after input on the stack, overflowing the input buffer allows us to overwrite the value of num. If the value of num is changed to 65, the following win function is triggered. So, if we are able to overflow input with more than 16 bytes, we can overwrite the value of num to be 65, in order to trigger the win function. Since input is a char array, but num is an integer value, we need to overflow input with a char value th

## Objective

Reproduce the documented solution for local-target and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Context
- Vulnerability
- Exploitation

## Tools

gdb, checksec, file

## Phases

### analysis: Context

The local-target challenge authors provide a challenge instance that must be launched. Upon start, the instance provides a domain and port to connect to the challenge, as well as a compiled challenge binary local-target as well the corresponding source code local-target.c. Since stack canaries are not enabled in this program, it is easier to overwrite stack variables. As well, PIE is not enabled either, which mean variables are located in fixed locations. From the source code, we see that there

**Expected:** $ checksec local-target
[*] '/ctf-writeups/picoctf/crypto/local-target/local-target'
    Arch:       amd64-64-little
    RELRO:      Partial RELRO
    Stack:      No canary found
    NX:         NX enabled
    PIE:        No PIE (0x400000)
    SHSTK:      Enabled
    IBT:        Enabled
    Stripped:   No

### analysis: Vulnerability

The vulnerability in the code is at line 15, where gets() is called on the input buffer. This is a classic stack buffer overflow vulnerability CWE-121 num is declared at the beginning of the main function on line 11 right under the input buffer: Since num is declared directly after input on the stack, overflowing the input buffer allows us to overwrite the value of num. If the value of num is changed to 65, the following win function is triggered. So, if we are able to overflow input with more t

**Expected:** char input[16];
  int num = 64;
...
if( num == 65 ){
    printf("You win!\n");
    fflush(stdout);
    // Open file
    fptr = fopen("flag.txt", "r");
    if (fptr == NULL)
    {
        printf("Cannot open file.\n");
        fflush(stdout);
        exit(0);
    }

### exploitation: Exploitation

The exploit involves a stack-based buffer overflow, known coloquially as "smashing the stack", see *Smashing the Stack for Fun and Profit*. We should expect that since the buffer is 16 bytes, that overflowing 17 bytes worth of the character A will change the value of num to 65. However, this doesn't work, so there must be some padding between the two variables, so we need to calculate the offset between input and num on the stack. We can use gdb to analyse the binary at runtime, or we could also

**Expected:** 00:0000│ rax rsp 0x7fffffffdbd0 ◂— 'AAAAAAAAAAAAAAAAA'
01:0008│-018     0x7fffffffdbd8 ◂— 'AAAAAAAAA'
02:0010│-010     0x7fffffffdbe0 ◂— 0x41 /* 'A' */
03:0018│-008     0x7fffffffdbe8 ◂— 0x40 /* num */
...
00:0000│ rax rsp 0x7fffffffdbe0 ◂— 'AAAAAAAAAAAAAAAAAAAAAAAAA'
... ↓            2 skipped
03:0018│-008     0x7fffffffdbf8 ◂— 0x41 /* num rewritten to 'A' */
...
Stack grows down ↓

+----------------------------+
| Return Address            | ← [Higher memory]
+----------------------------+
| Old RBP                   |
+----------------------------+
| num (4 bytes)             | ← Offset -0x8
| padding (4 bytes)         | (To align 16-byte buffer below)
+----------------------------+
| input[16]                 | ← Offset -0x18
+----------------------------+

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `picoctf/pwn/local-target/README.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/pwn/local-target/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
