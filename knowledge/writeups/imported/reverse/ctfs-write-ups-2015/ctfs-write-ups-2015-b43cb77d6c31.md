# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-91948CB5B3F14ED7`
> Repository: ctfs/write-ups-2015
> Original path: whitehat-grand-prix-qualification-2015/reverse/dong-van/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/whitehat-grand-prix-qualification-2015/reverse/dong-van/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** Whitehat Grand Prix Qualification 2015
**Difficulty:** 

## Description

by polym This writeup is based on following writeups: Keywords: x86-64 Linux Binary Custom Encoding We are given a Zip that we extract to reveal a x86-64 executable for Linux: Running it: Analyzing the binary with radare2, we find several interesting strings (iz): We follow the Xref of the Good boy! Submit your flag :) string at address 0x0040376e and land in the main function: After the initial C++ shock, we can see that our input string, stored at rbp-0x40 (see 0x00401f87) is passed at the function sub._ZNSsC1ERKSs_112_490. We set a breakpoint at 0x00401fb9 in gdb-peda and have a look at the content of rbp-0x40 and rbp-0x30: We can see that both rbp-0x30 and rbp-0x40 contain a pointer 0x00

## Concept

by polym This writeup is based on following writeups: Keywords: x86-64 Linux Binary Custom Encoding We are given a Zip that we extract to reveal a x86-64 executable for Linux: Running it: Analyzing the binary with radare2, we find several interesting strings (iz): We follow the Xref of the Good boy! Submit your flag :) string at address 0x0040376e and land in the main function: After the initial C++ shock, we can see that our input string, stored at rbp-0x40 (see 0x00401f87) is passed at the function sub._ZNSsC1ERKSs_112_490. We set a breakpoint at 0x00401fb9 in gdb-peda and have a look at the content of rbp-0x40 and rbp-0x30: We can see that both rbp-0x30 and rbp-0x40 contain a pointer 0x00

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

gdb, strings, file, radare2

## Phases

### analysis: Write-up

by polym This writeup is based on following writeups: Keywords: x86-64 Linux Binary Custom Encoding We are given a Zip that we extract to reveal a x86-64 executable for Linux: Running it: Analyzing the binary with radare2, we find several interesting strings (iz): We follow the Xref of the Good boy! Submit your flag :) string at address 0x0040376e and land in the main function: After the initial C++ shock, we can see that our input string, stored at rbp-0x40 (see 0x00401f87) is passed at the fun

```bash
file re100_35d14595b17756b79556f6eca775c31a
re100_35d14595b17756b79556f6eca775c31a: Zip archive data, at least v2.0 to extract
7z x re100_35d14595b17756b79556f6eca775c31a

7-Zip [64] 9.20 Copyright (c) 1999-2010 Igor Pavlov 2010-11-18
p7zip Version 9.20 (locale=en_US.UTF-8,Utf16=on,HugeFiles=on,1 CPU)

Processing archive: re100_35d14595b17756b79556f6eca775c31a

Extracting Re100

Everything is Ok

Size: 37869
Compressed: 11582
file Re100
Re100: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=6c7c0504ab2f342427f59846298e97f9e4fbb98f, not stripped
```

**Expected:** [0x004016c0]> iz
[...]
vaddr=0x004036f8 paddr=0x000036f8 ordinal=002 sz=65 len=64 section=.rodata type=ascii string=ELF8n0BKxOCbj/WU9mwle4cG6hytqD+P3kZ7AzYsag2NufopRSIVQHMXJri51Tdv
vaddr=0x0040373c paddr=0x0000373c ordinal=003 sz=5 len=4 section=.rodata type=ascii string=0000
vaddr=0x00403741 paddr=0x00003741 ordinal=004 sz=20 len=19 section=.rodata type=ascii string=Input your secret: 
<REDACTED_SECRET> paddr=0x00003755 ordinal=005 sz=25 len=24 section=.rodata type=ascii string=ms4otszPhcr7tMmzGMkHyFn=
vaddr=0x0040376e paddr=0x0000376e ordinal=006 sz=30 len=29 section=.rodata type=ascii string=Good boy! Submit your flag :)
vaddr=0x0040378c paddr=0x0000378c ordinal=007 sz=11 len=10 section=.rodata type=ascii string=Too bad :(
[...]

### analysis: Write-up (command 2)

by polym This writeup is based on following writeups: Keywords: x86-64 Linux Binary Custom Encoding We are given a Zip that we extract to reveal a x86-64 executable for Linux: Running it: Analyzing the binary with radare2, we find several interesting strings (iz): We follow the Xref of the Good boy! Submit your flag :) string at address 0x0040376e and land in the main function: After the initial C++ shock, we can see that our input string, stored at rbp-0x40 (see 0x00401f87) is passed at the fun

```bash
chmod u+x ./Re100
./Re100
Input your secret: <REDACTED_SECRET>
Too bad :($
```

**Expected:** [0x004016c0]> iz
[...]
vaddr=0x004036f8 paddr=0x000036f8 ordinal=002 sz=65 len=64 section=.rodata type=ascii string=ELF8n0BKxOCbj/WU9mwle4cG6hytqD+P3kZ7AzYsag2NufopRSIVQHMXJri51Tdv
vaddr=0x0040373c paddr=0x0000373c ordinal=003 sz=5 len=4 section=.rodata type=ascii string=0000
vaddr=0x00403741 paddr=0x00003741 ordinal=004 sz=20 len=19 section=.rodata type=ascii string=Input your secret: 
<REDACTED_SECRET> paddr=0x00003755 ordinal=005 sz=25 len=24 section=.rodata type=ascii string=ms4otszPhcr7tMmzGMkHyFn=
vaddr=0x0040376e paddr=0x0000376e ordinal=006 sz=30 len=29 section=.rodata type=ascii string=Good boy! Submit your flag :)
vaddr=0x0040378c paddr=0x0000378c ordinal=007 sz=11 len=10 section=.rodata type=ascii string=Too bad :(
[...]

### analysis: Write-up (command 3)

by polym This writeup is based on following writeups: Keywords: x86-64 Linux Binary Custom Encoding We are given a Zip that we extract to reveal a x86-64 executable for Linux: Running it: Analyzing the binary with radare2, we find several interesting strings (iz): We follow the Xref of the Good boy! Submit your flag :) string at address 0x0040376e and land in the main function: After the initial C++ shock, we can see that our input string, stored at rbp-0x40 (see 0x00401f87) is passed at the fun

```bash
gdb ./Re100
Reading symbols from ./Re100...(no debugging symbols found)...done.
gdb-peda$ b *0x00401fb9
Breakpoint 1 at 0x401fb9
gdb-peda$ r
Starting program: /tmp/here/Re100
[...]
Breakpoint 1, 0x0000000000401fb9 in main ()
gdb-peda$ x/wx $rbp-0x30
0x7fffffffe440: 0x00606028
gdb-peda$ x/wx $rbp-0x40
0x7fffffffe430: 0x00606028
gdb-peda$ x/wx 0x00606028
0x606028: 0x37333331
```

**Expected:** [0x004016c0]> iz
[...]
vaddr=0x004036f8 paddr=0x000036f8 ordinal=002 sz=65 len=64 section=.rodata type=ascii string=ELF8n0BKxOCbj/WU9mwle4cG6hytqD+P3kZ7AzYsag2NufopRSIVQHMXJri51Tdv
vaddr=0x0040373c paddr=0x0000373c ordinal=003 sz=5 len=4 section=.rodata type=ascii string=0000
vaddr=0x00403741 paddr=0x00003741 ordinal=004 sz=20 len=19 section=.rodata type=ascii string=Input your secret: 
<REDACTED_SECRET> paddr=0x00003755 ordinal=005 sz=25 len=24 section=.rodata type=ascii string=ms4otszPhcr7tMmzGMkHyFn=
vaddr=0x0040376e paddr=0x0000376e ordinal=006 sz=30 len=29 section=.rodata type=ascii string=Good boy! Submit your flag :)
vaddr=0x0040378c paddr=0x0000378c ordinal=007 sz=11 len=10 section=.rodata type=ascii string=Too bad :(
[...]

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `whitehat-grand-prix-qualification-2015/reverse/dong-van/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/whitehat-grand-prix-qualification-2015/reverse/dong-van/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
