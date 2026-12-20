# ropfu

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CC8C781EE225C82B`
> Repository: CUCTF/ctf-writeups
> Original path: picoctf/pwn/ropfu/README.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/pwn/ropfu/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** picoCTF
**Difficulty:** 

## Description

This challenge provides a Linux CLI program with a stack buffer overflow vulnerability that is exploited by executing shellcode on the executable stack. The exploit uses a single ROP gadget to jump into the stack. Artifacts: chall/vuln: vulnerable executable program provided by challenge authors chall/vuln.c: vulnerable program source code provided by challenge authors solve.py: exploit script that executes /bin/sh shellcode in the vulnerable process gadgets.txt: ROP gadgets in chall/vuln found by the ROPgadget utility Dockerfile: container image file configured with the vulnerable program and debugging environments to analyze the program and develop the exploit

## Concept

The vuln program contains a stack buffer overwrite vulnerability in the vuln function. vuln.c line 12 contains a call to libc gets to read user input from stdin: The gets manual page warns of the security problems of the gets libc function: Never use this function. gets() reads a line from stdin into the buffer pointed to by s until either a terminating newline or EOF, which it replaces with a null byte ('\0'). No check for buffer overrun is performed Therefore, an attacker can overwrite the 16 byte stack-allocated buf buffer to write to addresses beyond the buffer. Because gets reads until a newline or EOF, the number of bytes written can be almost arbitrarily large, likely limited only by

## Objective

Reproduce the documented solution for ropfu and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Context
- Context (command 2)
- Vulnerability
- Vulnerability (command 2)

## Tools

python, pwntools, gdb, checksec, file, docker

## Phases

### analysis: Context

The ropfu challenge authors provide a domain and port to connect to the challenge. They also provide a copy of the compiled challenge binary (chall/vuln) and the source code used to produce the binary (chall/vuln.c). vuln is a 32-bit x86 Linux userspace program. It runs as a CLI program and reads input from stdin and prints to stdout. The program functions only to prompt the user to enter a line of text, receive that text, and then exit: The binary is statically compiled without standard exploit

```bash
./chall/vuln
How strong is your ROP-fu? Snatch the shell from my hand, grasshopper!
hello
```

**Expected:** shows that *stack canaries are not checked*.

### analysis: Context (command 2)

The ropfu challenge authors provide a domain and port to connect to the challenge. They also provide a copy of the compiled challenge binary (chall/vuln) and the source code used to produce the binary (chall/vuln.c). vuln is a 32-bit x86 Linux userspace program. It runs as a CLI program and reads input from stdin and prints to stdout. The program functions only to prompt the user to enter a line of text, receive that text, and then exit: The binary is statically compiled without standard exploit

```bash
file chall/vuln
chall/vuln: ELF 32-bit LSB executable, Intel 80386, version 1 (GNU/Linux), statically linked, BuildID[sha1]=232215a502491a549a155b1a790de97f0c433482, for GNU/Linux 3.2.0, not stripped

checksec chall/vuln
[*] '/home/andreas/ctf/picoctf/pwn/ropfu/chall/vuln'
    Arch:       i386-32-little
    RELRO:      Partial RELRO
    Stack:      Canary found
    NX:         NX unknown - GNU_STACK missing
    PIE:        No PIE (0x8048000)
    Stack:      Executable
    RWX:        Has RWX segments
    Stripped:   No

readelf -l chall/vuln

Program Headers:
  Type           Offset   VirtAddr   PhysAddr   FileSiz MemSiz  Flg Align
  LOAD           0x000000 0x08048000 0x08048000 0x001e8 0x001e8 R   0x1000
  LOAD           0x001000 0x08049000 0x08049000 0x6a950 0x6a950 R E 0x1000
  LOAD           0x06c000 0x080b4000 0x080b4000 0x2e42d 0x2e42d R   0x1000
  LOAD           0x09a6a0 0x080e36a0 0x080e36a0 0x02c18 0x03950 RW  0x1000
  NOTE           0x000134 0x08048134 0x08048134 0x00044 0x00044 R   0x4
  TLS            0x09a6a0 0x080e36a0 0x080e36a0 0x00010 0x00030 R   0x4
  GNU_STACK      0x000000 0x00000000 0x00000000 0x00000 0x00000 RWE 0x10
  GNU_RELRO      0x09a6a0 0x080e36a0 0x080e36a0 0x01960 0x01960 R   0x1
```

**Expected:** shows that *stack canaries are not checked*.

### analysis: Vulnerability

The vuln program contains a stack buffer overwrite vulnerability in the vuln function. vuln.c line 12 contains a call to libc gets to read user input from stdin: The gets manual page warns of the security problems of the gets libc function: Never use this function. gets() reads a line from stdin into the buffer pointed to by s until either a terminating newline or EOF, which it replaces with a null byte ('\0'). No check for buffer overrun is performed Therefore, an attacker can overwrite the 16

Documented artifact:
void vuln() {
  char buf[16];
  printf("How strong is your ROP-fu? Snatch the shell from my hand, grasshopper!\n");
  return gets(buf);
}

### analysis: Vulnerability (command 2)

The vuln program contains a stack buffer overwrite vulnerability in the vuln function. vuln.c line 12 contains a call to libc gets to read user input from stdin: The gets manual page warns of the security problems of the gets libc function: Never use this function. gets() reads a line from stdin into the buffer pointed to by s until either a terminating newline or EOF, which it replaces with a null byte ('\0'). No check for buffer overrun is performed Therefore, an attacker can overwrite the 16

```bash
./chall/vuln
How strong is your ROP-fu? Snatch the shell from my hand, grasshopper!
aaaaaaaaaaaaaaaaaaaaaaaaaaaa
Segmentation fault (core dumped)
```

### exploitation: Exploitation

Exploit overview: the exploit uses a local stack buffer overflow to achieve arbitrary code execution by jumping to attacker-controlled data written to the executable stack. Exploit mitigation considerations: the vuln function does not check for a correct stack canary; therefore, overwriting the saved return address on the stack is not protected. the stack is executable; therefore, any data that the attacker writes to the stack can be executed if the eip register points to it. PIE is disabled; th

**Expected:** 0                                28         32
[---------------padding---------][efbeaddde]
...
eax
 |
 V
 0                               28        32
 [--------------padding---------][@JMP-EAX]
...
eax
 |
 V
 0                               28        32
 [shellcode][---padding---------][@JMP-EAX]
...
eax
 |
 V
 0           2                    28        32
 [jmp $+0x20][---padding---------][@JMP-EAX][----shellcode----]
  |                                          ^
  |                                          |
  --------------------------------------------

### analysis: Remediation

To patch the vulnerability, the gets function call should be replaced with a size-sensitive function call like fgets, and restricted to only read as many bytes as are allocated: Compiling the program with standard exploit mitigations would make the vulnerability more difficult to exploit: a stack canary would prevent turning the local overwrite into instruction pointer control. PIE would prevent the use of program instructions as ROP gadgets. a non-executable stack would prevent the execution of

Documented artifact:
void vuln() {
  char buf[16];
  printf("How strong is your ROP-fu? Snatch the shell from my hand, grasshopper!\n");
  return fgets(buf, sizeof buf, stdin);
}

### analysis: Configuration Notes

Use container for development: Execute solution script against local target in container: Execute solution script and start GDB for debugging target locally in container: Execute solution script against remote target (ensure that the instance is running in the picoCTF dashboard and that the URL and port are updated in the script):

```bash
docker build -t pico-ropfu -f Dockerfile
docker run --rm -it -p $(pwd):/ctf pico-ropfu /bin/bash
```

### analysis: Configuration Notes (command 2)

Use container for development: Execute solution script against local target in container: Execute solution script and start GDB for debugging target locally in container: Execute solution script against remote target (ensure that the instance is running in the picoCTF dashboard and that the URL and port are updated in the script):

```bash
python3 solve.py

[+] Starting local process '/ctf/chall/vuln': pid 88
[*] Switching to interactive mode
cat chall/flag.txt
THIS_IS_THE_FLAGTHIS_IS_THE_FLAGTHIS_IS_THE_FLAGTHIS_IS_THE_FLAG
```

### analysis: Configuration Notes (command 3)

Use container for development: Execute solution script against local target in container: Execute solution script and start GDB for debugging target locally in container: Execute solution script against remote target (ensure that the instance is running in the picoCTF dashboard and that the URL and port are updated in the script):

Documented artifact:
# Must start tmux session before script executes.
tmux

python3 solve.py GDB

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `picoctf/pwn/ropfu/README.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/pwn/ropfu/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
