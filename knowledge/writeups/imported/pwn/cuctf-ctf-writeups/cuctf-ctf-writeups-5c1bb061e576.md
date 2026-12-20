# format string 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5B629B4EEE02AF03`
> Repository: CUCTF/ctf-writeups
> Original path: picoctf/pwn/formatstring3/README.md
> Source: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/pwn/formatstring3/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `rop`
**Platform:** picoCTF
**Difficulty:** 

## Description

This challenge provides a Linux CLI program with a format string vulnerability that is exploited by overwriting the Global Offset Table (GOT) in order to redirect a function call . Artifacts: chall/format-string-3: vulnerable executable program provided by challenge authors chall/format-string-3.c: vulnerable program source code provided by challenge authors chall/ld-linux-x86-64.so.2: dynamic linker that ensures the correct library is loaded and used chall/libc.so.6: version of the C standard library used to create the executable solve.py: exploit script that executes /bin/sh shellcode

## Concept

The format-string-3 program contains a format string vulnerability in the main function. format-string-3.c line 26 contains a call to printf to print out a buffer containing user input through stdin: The call printf(buf) presents a format string vulnerability. The first argument of a call to printf is the format string which specifies to the program how the remaining arguments should be interpreted. For example, a correct call could be printf("%p", buf) where %p means to treat buf as a pointer and print it as an address. This means that for printf(buf), buf can contain special format strings that can manipulate the program.

## Objective

Reproduce the documented solution for format string 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Context
- Context (command 2)
- Vulnerability
- Vulnerability (command 2)

## Tools

netcat, checksec, objdump, strings, file

## Phases

### analysis: Context

The format string 3 challenge authors provide a domain and port to connect to the challenge. They also provide a copy of the compiled challenge binary (chall/format-string-3), the source code used to produce the binary (chall/format-string-3.c), an interpreter (ld-linux-x86-64.so.2), and libc (chall/libc.so.6) file. The format-string-3 must be run in the same directory as the last two files in order for these two files (custom loader and library) to be used on the executable as intended. format

```bash
./format-string-3
Howdy gamers!
Okay I'll be nice. Here's the address of setvbuf in libc: 0x7f9bdcb643f0
hi
hi
/bin/sh

./format-string-3
Howdy gamers!
Okay I'll be nice. Here's the address of setvbuf in libc: 0x7fae922243f0

/bin/sh
```

### analysis: Context (command 2)

The format string 3 challenge authors provide a domain and port to connect to the challenge. They also provide a copy of the compiled challenge binary (chall/format-string-3), the source code used to produce the binary (chall/format-string-3.c), an interpreter (ld-linux-x86-64.so.2), and libc (chall/libc.so.6) file. The format-string-3 must be run in the same directory as the last two files in order for these two files (custom loader and library) to be used on the executable as intended. format

```bash
file chall/format-string-3
chall/format-string-3: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter ./ld-linux-x86-64.so.2, for GNU/Linux 3.2.0, BuildID[sha1]=54e1c4048a725df868e9a10dc975a46e8d8e5e92, not stripped

checksec format-string-3
[*] '/home/aw3515-picoctf/chall/format-string-3'
    Arch:       amd64-64-little
    RELRO:      Partial RELRO
    Stack:      Canary found
    NX:         NX enabled
    PIE:        No PIE (0x3ff000)
    RUNPATH:    b'.'
    SHSTK:      Enabled
    IBT:        Enabled
    Stripped:   No

checksec libc.so.6
[*] '/home/aw3515-picoctf/chall/libc.so.6'
    Arch:       amd64-64-little
    RELRO:      Full RELRO
    Stack:      Canary found
    NX:         NX enabled
    PIE:        PIE enabled
    SHSTK:      Enabled
    IBT:        Enabled
```

### analysis: Vulnerability

The format-string-3 program contains a format string vulnerability in the main function. format-string-3.c line 26 contains a call to printf to print out a buffer containing user input through stdin: The call printf(buf) presents a format string vulnerability. The first argument of a call to printf is the format string which specifies to the program how the remaining arguments should be interpreted. For example, a correct call could be printf("%p", buf) where %p means to treat buf as a pointer a

Documented artifact:
int main() {
        char *all_strings[MAX_STRINGS] = {NULL};
        char buf[1024] = {'\0'};

        setup();
        hello();

        fgets(buf, 1024, stdin);
        printf(buf);

        puts(normal_string);

        return 0;
}

### analysis: Vulnerability (command 2)

The format-string-3 program contains a format string vulnerability in the main function. format-string-3.c line 26 contains a call to printf to print out a buffer containing user input through stdin: The call printf(buf) presents a format string vulnerability. The first argument of a call to printf is the format string which specifies to the program how the remaining arguments should be interpreted. For example, a correct call could be printf("%p", buf) where %p means to treat buf as a pointer a

```bash
./chall/vuln
How strong is your ROP-fu? Snatch the shell from my hand, grasshopper!
hi%p.%p.%p.
hi0x7fdb2c525963.0xfbad208b.0x7ffd8f5f0560.
/bin/sh
```

### exploitation: Exploitation

Exploit overview: the exploit uses a format string vulnerabiliy with printf to overwrite the Global Offset Table so that the a call to puts will invoke system instead, causing it to execute \bin\sh as a command instead of printing it as a string. Exploit mitigation considerations: the format-string-3 program has PIE disabled, so the PLT and GOT entries addresses are fixed across each run. format-string-3 has Partial RELRO, allowing us to write over the Global Offset Table as opposed to with Full

```bash
readelf -s libc.so.6 | grep system
  1511: 000000000004f760    45 FUNC    WEAK   DEFAULT   16 system@@GLIBC_2.2.5

readelf -s libc.so.6 | grep setvbuf
  1300: 000000000007a3f0   608 FUNC    WEAK   DEFAULT   16 setvbuf@@GLIBC_2.2.5
```

**Expected:** output, we can find where puts() entry is in the Global Offset Table is.

### exploitation: Exploitation (command 2)

Exploit overview: the exploit uses a format string vulnerabiliy with printf to overwrite the Global Offset Table so that the a call to puts will invoke system instead, causing it to execute \bin\sh as a command instead of printing it as a string. Exploit mitigation considerations: the format-string-3 program has PIE disabled, so the PLT and GOT entries addresses are fixed across each run. format-string-3 has Partial RELRO, allowing us to write over the Global Offset Table as opposed to with Full

```bash
objdump -d format-string-3

Disassembly of section .plt.sec:

0000000000401080 :
  401080:       f3 0f 1e fa             endbr64
  401084:       f2 ff 25 8d 2f 00 00    bnd jmp *0x2f8d(%rip)        # 404018 
  40108b:       0f 1f 44 00 00          nopl   0x0(%rax,%rax,1)
```

**Expected:** output, we can find where puts() entry is in the Global Offset Table is.

### exploitation: Exploitation (command 3)

Exploit overview: the exploit uses a format string vulnerabiliy with printf to overwrite the Global Offset Table so that the a call to puts will invoke system instead, causing it to execute \bin\sh as a command instead of printing it as a string. Exploit mitigation considerations: the format-string-3 program has PIE disabled, so the PLT and GOT entries addresses are fixed across each run. format-string-3 has Partial RELRO, allowing us to write over the Global Offset Table as opposed to with Full

Documented artifact:
Before                                                

        GOT:                    libc.6.so:
        +----------------+      +----------------+
puts -> |    0x404018    | ->   |  puts address  |            
        |                |      +----------------+
        +----------------+      |      ...       |
                                +----------------+
                                | system address |
                                +----------------+

After                                                

        GOT:                    libc.6.so:
        +----------------+      +----------------+
puts -> |    0x404018    | _    |  puts address  |            
        |                |  |   +----------------+
        +----------------+  |   |      ...       |
                            |   +----------------+
                             -> | system address |
                                +----------------+

**Expected:** output, we can find where puts() entry is in the Global Offset Table is.

### analysis: Remediation

To patch the vulnerability, the printf(buf) should be replaced with a proper format string as the first argument so that user input can't be treated as one. For example, it could instead be printf("%s", buf) which will treat and print buf as a string: Compiling the program with standard exploit mitigations would make the vulnerability more difficult to exploit: PIE would have made addresses less predictable and more random Full RELRO would make the Global Offset Table read-only, preventing GOT e

Documented artifact:
int main() {
	char *all_strings[MAX_STRINGS] = {NULL};
	char buf[1024] = {'\0'};

	setup();
	hello();	

	fgets(buf, 1024, stdin);	
	printf("%s", buf);

	puts(normal_string);

	return 0;
}

## Source

- Repository: `CUCTF/ctf-writeups`
- Path: `picoctf/pwn/formatstring3/README.md`
- Commit: `735ab9bae56924b6ef14323a8f57b96076d0c19c`
- URL: https://github.com/CUCTF/ctf-writeups/blob/735ab9bae56924b6ef14323a8f57b96076d0c19c/picoctf/pwn/formatstring3/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
