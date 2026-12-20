# Pwn1

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDE6629DEAF42C0E`
> Repository: Dvd848/CTFs
> Original path: 2019_TAMUctf/Pwn1.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Pwn1.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** 2019 TAMUctf
**Difficulty:** 

## Description

A binary file was attached, in addition to an address and port.

## Concept

A binary file was attached, in addition to an address and port.

## Objective

Reproduce the documented solution for Pwn1 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:
- Solution: (command 2)
- Solution: (command 3)

## Tools

python, pwntools, strings, file, radare2

## Phases

### exploitation: Solution:

Let's run the binary: So we need to answer the question in order to proceed. The first place to search for an answer is strings: Sir Lancelot of Camelot seems like a reasonable response. So we moved past the first question, new we are requested to provide a quest. To seek the Holy Grail. makes most sense, given the strings in the binary: So far, so good. But what is the secret? Looks like we'll have to open the binary with a disassembler after all: Here's an overview of the main function: We can

```bash
root@kali:/media/sf_CTFs/tamu/Pwn1# ./pwn1
Stop! Who would cross the Bridge of Death must answer me these questions three, ere the other side he see.
What... is your name?
test
I don't know that! Auuuuuuuugh!
```

**Expected:** root@kali:/media/sf_CTFs/tamu/Pwn1# strings pwn1
[...]
Right. Off you go.
flag.txt
Stop! Who would cross the Bridge of Death must answer me these questions three, ere the other side he see.
What... is your name?
Sir Lancelot of Camelot
I don't know that! Auuuuuuuugh!
What... is your quest?
To seek the Holy Grail.
What... is my secret?
[...]
...
root@kali:/media/sf_CTFs/tamu/Pwn1# r2 pwn1
 -- R2 loves everyone, even Java coders, but less than others
[0x000005c0]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x000005c0]> afl
0x00000000   48 1236 -> 1242 sym.imp.__cxa_finalize
0x000004d4    3 35           sym._init
0x00000510    1 6            sym.imp.strcmp
0x00000520    1 6            sym.imp.gets
0x00000530    1 6            sym.imp.fgets
0x00000540    1 6            sym.imp._IO_getc
0x00000550    1 6            sym.imp.puts
0x00000560    1 6            sym.imp.exit
0x00000570    1 6

### exploitation: Solution: (command 2)

Let's run the binary: So we need to answer the question in order to proceed. The first place to search for an answer is strings: Sir Lancelot of Camelot seems like a reasonable response. So we moved past the first question, new we are requested to provide a quest. To seek the Holy Grail. makes most sense, given the strings in the binary: So far, so good. But what is the secret? Looks like we'll have to open the binary with a disassembler after all: Here's an overview of the main function: We can

```bash
root@kali:/media/sf_CTFs/tamu/Pwn1# echo "Sir Lancelot of Camelot" | ./pwn1
Stop! Who would cross the Bridge of Death must answer me these questions three, ere the other side he see.
What... is your name?
What... is your quest?
I don't know that! Auuuuuuuugh!
```

**Expected:** root@kali:/media/sf_CTFs/tamu/Pwn1# strings pwn1
[...]
Right. Off you go.
flag.txt
Stop! Who would cross the Bridge of Death must answer me these questions three, ere the other side he see.
What... is your name?
Sir Lancelot of Camelot
I don't know that! Auuuuuuuugh!
What... is your quest?
To seek the Holy Grail.
What... is my secret?
[...]
...
root@kali:/media/sf_CTFs/tamu/Pwn1# r2 pwn1
 -- R2 loves everyone, even Java coders, but less than others
[0x000005c0]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x000005c0]> afl
0x00000000   48 1236 -> 1242 sym.imp.__cxa_finalize
0x000004d4    3 35           sym._init
0x00000510    1 6            sym.imp.strcmp
0x00000520    1 6            sym.imp.gets
0x00000530    1 6            sym.imp.fgets
0x00000540    1 6            sym.imp._IO_getc
0x00000550    1 6            sym.imp.puts
0x00000560    1 6            sym.imp.exit
0x00000570    1 6

### exploitation: Solution: (command 3)

Let's run the binary: So we need to answer the question in order to proceed. The first place to search for an answer is strings: Sir Lancelot of Camelot seems like a reasonable response. So we moved past the first question, new we are requested to provide a quest. To seek the Holy Grail. makes most sense, given the strings in the binary: So far, so good. But what is the secret? Looks like we'll have to open the binary with a disassembler after all: Here's an overview of the main function: We can

```bash
root@kali:/media/sf_CTFs/tamu/Pwn1# { echo "Sir Lancelot of Camelot"; echo "To seek the Holy Grail."; } | ./pwn1
Stop! Who would cross the Bridge of Death must answer me these questions three, ere the other side he see.
What... is your name?
What... is your quest?
What... is my secret?
I don't know that! Auuuuuuuugh!
```

**Expected:** root@kali:/media/sf_CTFs/tamu/Pwn1# strings pwn1
[...]
Right. Off you go.
flag.txt
Stop! Who would cross the Bridge of Death must answer me these questions three, ere the other side he see.
What... is your name?
Sir Lancelot of Camelot
I don't know that! Auuuuuuuugh!
What... is your quest?
To seek the Holy Grail.
What... is my secret?
[...]
...
root@kali:/media/sf_CTFs/tamu/Pwn1# r2 pwn1
 -- R2 loves everyone, even Java coders, but less than others
[0x000005c0]> aaa
[x] Analyze all flags starting with sym. and entry0 (aa)
[x] Analyze function calls (aac)
[x] Analyze len bytes of instructions for references (aar)
[x] Constructing a function name for fcn.* and sym.func.* functions (aan)
[x] Type matching analysis for all functions (afta)
[x] Use -AA or aaaa to perform additional experimental analysis.
[0x000005c0]> afl
0x00000000   48 1236 -> 1242 sym.imp.__cxa_finalize
0x000004d4    3 35           sym._init
0x00000510    1 6            sym.imp.strcmp
0x00000520    1 6            sym.imp.gets
0x00000530    1 6            sym.imp.fgets
0x00000540    1 6            sym.imp._IO_getc
0x00000550    1 6            sym.imp.puts
0x00000560    1 6            sym.imp.exit
0x00000570    1 6

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_TAMUctf/Pwn1.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_TAMUctf/Pwn1.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
