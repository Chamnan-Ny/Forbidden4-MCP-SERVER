# Treat Me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B7A01E376666D5FA`
> Repository: ByteBandits/writeups
> Original path: inferno-ctf-2019/pwn/treat/vn-ki/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/inferno-ctf-2019/pwn/treat/vn-ki/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `mitigations`
**Platform:** Inferno CTF 2019
**Difficulty:** 

## Description

Let's, check the binary. Reversing the binary, we see there are 3 inputs. 1. Our name, stored in .bss, i.e. we know the address of this without leaking. 2. Choice, this is a buffer on the stack. 3. Feedback, this is the same buffer as 2. All the inputs are taken using a custom function which will terminate the input at null and newline. I initally thought of a ret2plt, but the null characters will be a problem. Inspecting more we discover another function. Well, well, well, what do we have here. This function calls system on the environment variable TREAT. The attack vector is quite clear now. Overwrite the environment variables on the stack to point to TREAT=/bin/sh. For that we have to fin

## Concept

Reproduce the documented solution for Treat Me and recover the flag.

## Objective

Reproduce the documented solution for Treat Me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/2 snippets parsed; none executed.

## Indicators

- buffer-overflow

## Tools

python, pwntools, gdb, checksec

## Phases

### analysis: Points: 200

Let's, check the binary. Reversing the binary, we see there are 3 inputs. 1. Our name, stored in .bss, i.e. we know the address of this without leaking. 2. Choice, this is a buffer on the stack. 3. Feedback, this is the same buffer as 2. All the inputs are taken using a custom function which will terminate the input at null and newline. I initally thought of a ret2plt, but the null characters will be a problem. Inspecting more we discover another function. Well, well, well, what do we have here.

```bash
checksec ./treat
[*] '/home/vn-ki/ctf/inferno/treat/treat'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE (0x400000)
```

**Expected:** we see there are 3 inputs.

### analysis: Points: 200 (command 2)

Let's, check the binary. Reversing the binary, we see there are 3 inputs. 1. Our name, stored in .bss, i.e. we know the address of this without leaking. 2. Choice, this is a buffer on the stack. 3. Feedback, this is the same buffer as 2. All the inputs are taken using a custom function which will terminate the input at null and newline. I initally thought of a ret2plt, but the null characters will be a problem. Inspecting more we discover another function. Well, well, well, what do we have here.

```c
void FUN_00401186(void)
{
  char *__command;

  puts("You want some special treat?\nHere you go");
  __command = getenv("TREAT");
  system(__command);
  return;
}
```

**Expected:** we see there are 3 inputs.

### analysis: Points: 200 (command 3)

Let's, check the binary. Reversing the binary, we see there are 3 inputs. 1. Our name, stored in .bss, i.e. we know the address of this without leaking. 2. Choice, this is a buffer on the stack. 3. Feedback, this is the same buffer as 2. All the inputs are taken using a custom function which will terminate the input at null and newline. I initally thought of a ret2plt, but the null characters will be a problem. Inspecting more we discover another function. Well, well, well, what do we have here.

```bash
pwndbg> x/gx (char **)environ
0x7fffffffdea8: 0x00007fffffffe212
pwndbg> distance 0x7fffffffddb8 0x7fffffffdea8
0x7fffffffddb8->0x7fffffffdea8 is 0xf0 bytes (0x1e words)
```

**Expected:** we see there are 3 inputs.

## Source

- Repository: `ByteBandits/writeups`
- Path: `inferno-ctf-2019/pwn/treat/vn-ki/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/inferno-ctf-2019/pwn/treat/vn-ki/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
