# Unknown

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55B62ACF8939C2B4`
> Repository: HeroCTF/HeroCTF_v5
> Original path: Pwn/Unknown/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Pwn/Unknown/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** HeroCTF V 5
**Difficulty:** 

## Description

????????????? Format : <REDACTED_FLAG> Author : SoEasY

## Concept

????????????? Format : <REDACTED_FLAG> Author : SoEasY

## Objective

Reproduce the documented solution for Unknown and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write Up
- Write Up (command 2)
- Write Up (command 3)

## Tools

checksec, file

## Phases

### analysis: Write Up

Let's get some informations about the binary and launch it. Alright, it lookes like a binary written directly in asm, let's take a look at what's going on in IDA. The _start looks like this: So here we can recognise the "Hello" message which is printed, and the "Good bye" message which is copied to the unknown buffer in the .bss section. Then, unknown is printed. The get_input() function is basic: signed int64 get_input() { char buffer[32]; // [rsp+0h] [rbp-20h] BYREF return sys_read(0, buffer,

```bash
file ./unknown
./unknown: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), statically linked, not stripped

checksec ./unknown
[*] '/home/soeasy/GitHub/HeroCTF_v5/Pwn/Unknown/unknown'
    Arch:     amd64-64-little
    RELRO:    No RELRO
    Stack:    No canary found
    NX:       NX disabled
    PIE:      No PIE (0x400000)
    RWX:      Has RWX segments

./unknown
Hello. Input please: jajajajaja
Thanks. Good bye.
```

**Expected:** So, we have everything we need to write `/bin/sh` in memory and call SYS_EXECVE to spawn a shell! Let's look a the parameters regiters for this syscall.
...
We can control RAX and RDI, now we need to find a solution for RDX and RAX. Using ROPgadget, we can find some new gadgets and one can be used to set RDX to 0:
...
According to the documentation, this instruction will sign-extend the EAX register into the EDX:EAX register pair. If EAX contains an unsigned value (sign bit is 0), the instruction will set RDX to 0.

For the RSI problem, let's take a look at the utilisation of RSI in the code to predict it's value when our ROPchain will be executed (after the `ret` of the function `get_input()`). This is the function in asm:

### analysis: Write Up (command 2)

Let's get some informations about the binary and launch it. Alright, it lookes like a binary written directly in asm, let's take a look at what's going on in IDA. The _start looks like this: So here we can recognise the "Hello" message which is printed, and the "Good bye" message which is copied to the unknown buffer in the .bss section. Then, unknown is printed. The get_input() function is basic: signed int64 get_input() { char buffer[32]; // [rsp+0h] [rbp-20h] BYREF return sys_read(0, buffer,

```c
void __noreturn start()
{
  signed __int64 v0; // rax
  signed __int64 v1; // rax

  strcpy(unknown, "Thanks. Good bye.\n");
  unknown[19] = 0;
  *(_DWORD *)&unknown[20] = 0;

  v0 = sys_write(1u, "Hello. Input please: ", 0x16uLL);
  get_input();

  v1 = sys_write(1u, unknown, 18uLL);
  exit(1);
}
```

**Expected:** So, we have everything we need to write `/bin/sh` in memory and call SYS_EXECVE to spawn a shell! Let's look a the parameters regiters for this syscall.
...
We can control RAX and RDI, now we need to find a solution for RDX and RAX. Using ROPgadget, we can find some new gadgets and one can be used to set RDX to 0:
...
According to the documentation, this instruction will sign-extend the EAX register into the EDX:EAX register pair. If EAX contains an unsigned value (sign bit is 0), the instruction will set RDX to 0.

For the RSI problem, let's take a look at the utilisation of RSI in the code to predict it's value when our ROPchain will be executed (after the `ret` of the function `get_input()`). This is the function in asm:

### analysis: Write Up (command 3)

Let's get some informations about the binary and launch it. Alright, it lookes like a binary written directly in asm, let's take a look at what's going on in IDA. The _start looks like this: So here we can recognise the "Hello" message which is printed, and the "Good bye" message which is copied to the unknown buffer in the .bss section. Then, unknown is printed. The get_input() function is basic: signed int64 get_input() { char buffer[32]; // [rsp+0h] [rbp-20h] BYREF return sys_read(0, buffer,

Documented artifact:
We can see here an obvious buffer overflow. But how to exploit it ?

#### Exploit idea

If we take a look at the code we can see some obscure ROP gadgets.

**Expected:** So, we have everything we need to write `/bin/sh` in memory and call SYS_EXECVE to spawn a shell! Let's look a the parameters regiters for this syscall.
...
We can control RAX and RDI, now we need to find a solution for RDX and RAX. Using ROPgadget, we can find some new gadgets and one can be used to set RDX to 0:
...
According to the documentation, this instruction will sign-extend the EAX register into the EDX:EAX register pair. If EAX contains an unsigned value (sign bit is 0), the instruction will set RDX to 0.

For the RSI problem, let's take a look at the utilisation of RSI in the code to predict it's value when our ROPchain will be executed (after the `ret` of the function `get_input()`). This is the function in asm:

## Source

- Repository: `HeroCTF/HeroCTF_v5`
- Path: `Pwn/Unknown/README.md`
- Commit: `2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0`
- URL: https://github.com/HeroCTF/HeroCTF_v5/blob/2c5d2d263493f4c2ddc581f9eb4c5e8ac1ff4af0/Pwn/Unknown/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
