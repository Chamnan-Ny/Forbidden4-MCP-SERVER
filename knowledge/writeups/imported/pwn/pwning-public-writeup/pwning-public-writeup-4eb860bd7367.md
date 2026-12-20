# 7amebox1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DFECE4135D51D32D`
> Repository: pwning/public-writeup
> Original path: codegate2018/7amebox1/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/7amebox1/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Codegate 2018
**Difficulty:** 

## Description

The 7amebox challenge is built on a custom VM written in Python (with meaningless function names). The VM uses 7 bit bytes and three byte words with "middle endian" byte order, presumably a reference to cLEMENCy from DEFCON 24. To start, we annotated the VM implementation to use decent names and to add basic disassembly and debugging functionality. See the files in this directory for our modifications. Disassembling the program, we see a trivial stack buffer overflow with a hardcoded canary of 0x12345: The VM has no memory protections. Even though it appears to have a configuration option to NX (which was disabled on this challenge), the permission check is wrong: The exploit overwrites the return address to point into the stack buffer. Our flag reading shellcode didn't quite fit, so we used a stager to read larger shellcode to the bottom of the stack. Unfortunately, the time we spent ad

## Concept

The 7amebox challenge is built on a custom VM written in Python (with meaningless function names). The VM uses 7 bit bytes and three byte words with "middle endian" byte order, presumably a reference to cLEMENCy from DEFCON 24. To start, we annotated the VM implementation to use decent names and to add basic disassembly and debugging functionality. See the files in this directory for our modifications. Disassembling the program, we see a trivial stack buffer overflow with a hardcoded canary of 0x12345: The VM has no memory protections. Even though it appears to have a configuration option to NX (which was disabled on this challenge), the permission check is wrong: The exploit overwrites the return address to point into the stack buffer. Our flag reading shellcode didn't quite fit, so we used a stager to read larger shellcode to the bottom of the stack. Unfortunately, the time we spent ad

## Objective

Reproduce the documented solution for 7amebox1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 7amebox1 - Pwnable Challenge
- 7amebox1 - Pwnable Challenge (command 2)

## Tools

python

## Phases

### analysis: 7amebox1 - Pwnable Challenge

The 7amebox challenge is built on a custom VM written in Python (with meaningless function names). The VM uses 7 bit bytes and three byte words with "middle endian" byte order, presumably a reference to cLEMENCy from DEFCON 24. To start, we annotated the VM implementation to use decent names and to add basic disassembly and debugging functionality. See the files in this directory for our modifications. Disassembling the program, we see a trivial stack buffer overflow with a hardcoded canary of 0

```asm
main:
   9:  push bp
   b:  mov bp, sp
   d:  sub.t sp, #3c
  12:  mov r5, bp
  14:  sub.t r5, #3
  19:  mov r6, #12345
  1e:  st.t r6, [r5]
  20:  mov r0, #cd # "name>"
  25:  call writestr
  2a:  mov r1, #42
  2f:  mov r5, bp
  31:  sub.t r5, #3c
  36:  mov r0, r5
  38:  call read
  3d:  mov r0, #d3 "bye\n"
  42:  call writestr
  47:  mov r5, bp
  49:  sub.t r5, #3
  4e:  ld.t r6, [r5]
  50:  cmp.t r6, #12345
  55:  jne #5
  5a:  mov sp, bp
  5c:  pop bp
  5e:  ret
```

**Expected:** we see a trivial stack buffer overflow with a hardcoded canary of 0x12345: The VM has no memory protections.

### analysis: 7amebox1 - Pwnable Challenge (command 2)

The 7amebox challenge is built on a custom VM written in Python (with meaningless function names). The VM uses 7 bit bytes and three byte words with "middle endian" byte order, presumably a reference to cLEMENCy from DEFCON 24. To start, we annotated the VM implementation to use decent names and to add basic disassembly and debugging functionality. See the files in this directory for our modifications. Disassembling the program, we see a trivial stack buffer overflow with a hardcoded canary of 0

```python
def check_permission(self, addr, perm):
    if self.get_perm(addr) & (PERM_MAPPED | perm):
        return True
    else:
        return False
```

**Expected:** we see a trivial stack buffer overflow with a hardcoded canary of 0x12345: The VM has no memory protections.

## Source

- Repository: `pwning/public-writeup`
- Path: `codegate2018/7amebox1/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/codegate2018/7amebox1/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
