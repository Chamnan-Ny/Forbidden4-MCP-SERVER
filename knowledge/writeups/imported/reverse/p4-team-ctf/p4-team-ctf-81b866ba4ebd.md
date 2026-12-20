# smash (pwn 388p, 9 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DAB31A1F328D046B`
> Repository: p4-team/ctf
> Original path: 2020-09-19-tokyowesterns/smash/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-19-tokyowesterns/smash/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2020 09 19 Tokyowesterns
**Difficulty:** 

## Description

In the task we get: 64-bit Linux executable of the server application, libc shared library, "Software Development Emulator" from Intel that reports version "8.56.0 external" and the following loader script: The server application includes two vulnerabilities that are easy to spot. The first vulnerability is that unsanitized user input is passed as the format parameter when calling dprintf_chk at 0x126B: The second vulnerability is that subroutine sub_12E7 allocates stack buffer of insufficient size when called at 0x1290 and 0x12C9: However any attempts to change the return address via the stack buffer overflow vulnerability are unsuccessful. This is because of the CET mitigation that protect

## Concept

In the task we get: 64-bit Linux executable of the server application, libc shared library, "Software Development Emulator" from Intel that reports version "8.56.0 external" and the following loader script: The server application includes two vulnerabilities that are easy to spot. The first vulnerability is that unsanitized user input is passed as the format parameter when calling dprintf_chk at 0x126B: The second vulnerability is that subroutine sub_12E7 allocates stack buffer of insufficient size when called at 0x1290 and 0x12C9: However any attempts to change the return address via the stack buffer overflow vulnerability are unsuccessful. This is because of the CET mitigation that protect

## Objective

Reproduce the documented solution for smash (pwn 388p, 9 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis (command 2)
- Analysis (command 3)

## Tools

strings

## Phases

### analysis: Analysis

In the task we get: 64-bit Linux executable of the server application, libc shared library, "Software Development Emulator" from Intel that reports version "8.56.0 external" and the following loader script: The server application includes two vulnerabilities that are easy to spot. The first vulnerability is that unsanitized user input is passed as the format parameter when calling dprintf_chk at 0x126B: The second vulnerability is that subroutine sub_12E7 allocates stack buffer of insufficient s

Documented artifact:
#!/bin/sh

cd `dirname $0`
echo "Now loading..."
env -i ./sde/sde64 -no-follow-child -cet -cet_output_file /dev/null -- ./smash

**Expected:** return address via the stack buffer overflow vulnerability are unsuccessful.

### analysis: Analysis (command 2)

In the task we get: 64-bit Linux executable of the server application, libc shared library, "Software Development Emulator" from Intel that reports version "8.56.0 external" and the following loader script: The server application includes two vulnerabilities that are easy to spot. The first vulnerability is that unsanitized user input is passed as the format parameter when calling dprintf_chk at 0x126B: The second vulnerability is that subroutine sub_12E7 allocates stack buffer of insufficient s

Documented artifact:
.text:122C                 lea     rsi, aInputName ; "Input name > "
.text:1233                 mov     edi, 1
.text:1238                 mov     eax, 0
.text:123D                 call    dprintf@plt
.text:1242                 mov     esi, 20h        ; read_size
.text:1247                 mov     edi, 0          ; buffer
.text:124C                 call    sub_12E7        ; read string
.text:1251                 mov     [rbp+user_input], rax
.text:1255                 mov     rax, [rbp+user_input]
.text:1259                 mov     rdx, rax        ; format
.text:125C                 mov     esi, 1
.text:1261                 mov     edi, 1
.text:1266                 mov     eax, 0
.text:126B                 call    __dprintf_chk@plt

**Expected:** return address via the stack buffer overflow vulnerability are unsuccessful.

### analysis: Analysis (command 3)

In the task we get: 64-bit Linux executable of the server application, libc shared library, "Software Development Emulator" from Intel that reports version "8.56.0 external" and the following loader script: The server application includes two vulnerabilities that are easy to spot. The first vulnerability is that unsanitized user input is passed as the format parameter when calling dprintf_chk at 0x126B: The second vulnerability is that subroutine sub_12E7 allocates stack buffer of insufficient s

Documented artifact:
.text:1286                 mov     esi, 38h        ; read_size
.text:128B                 mov     edi, 0          ; buffer
.text:1290                 call    sub_12E7        ; read string
.text:1295                 mov     [rbp+user_input], rax
.text:1299                 mov     rax, [rbp+user_input]
.text:129D                 movzx   eax, byte ptr [rax]
.text:12A0                 or      eax, 20h
.text:12A3                 cmp     al, 'y'
.text:12A5                 jnz     short l_message_done
.text:12A7                 lea     rsi, aInputMessage ; "\nInput message > "
.text:12AE                 mov     edi, 1
.text:12B3                 mov     eax, 0
.text:12B8                 call    dprintf@plt
.text:12BD                 mov     rax, [rbp+user_input]
.text:12C1                 mov     esi, 38h        ; read_size
.text:12C6                 mov     rdi, rax        ; buffer
.text:12C9                 call    sub_12E7        ; read string
.text:12CE l_message_don

**Expected:** return address via the stack buffer overflow vulnerability are unsuccessful.

## Source

- Repository: `p4-team/ctf`
- Path: `2020-09-19-tokyowesterns/smash/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2020-09-19-tokyowesterns/smash/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
