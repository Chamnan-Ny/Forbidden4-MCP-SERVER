# stack

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F175A2498657397`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/stack/introduction.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/introduction.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** Unknown
**Difficulty:** 

## Description

When a function calls another function, it pushes a return pointer to the stack so the called function knows where to return when the called function finishes execution, it pops it off the stack again Because this value is saved on the stack, just like our local variables, if we write _more_ characters than the program expects, we can overwrite the value and redirect code execution to wherever we wish. Functions such as fgets() can prevent such easy overflow, but you should check how much is actually being read.

## Concept

The binary has two files - source.c and vuln; the latter is an ELF file, which is the executable format for Linux (it is recommended to follow along with this with a Virtual Machine of your own, preferably Linux). We're gonna use a tool called radare2 to analyse the behaviour of the binary when functions are called. The -d runs it while the -A performs analysis. We can disassemble main with s main seeks (moves) to main, while pdf stands for Print Disassembly Function (literally just disassembles it). The call to unsafe is at 0x080491bb, so let's break there. db stands for debug breakpoint, and just sets a breakpoint. A breakpoint is simply somewhere which, when reached, pauses the program fo

## Objective

Reproduce the documented solution for stack and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Analysis (command 2)
- Weaknesses

## Tools

file, radare2

## Phases

### analysis: Analysis

The binary has two files - source.c and vuln; the latter is an ELF file, which is the executable format for Linux (it is recommended to follow along with this with a Virtual Machine of your own, preferably Linux). We're gonna use a tool called radare2 to analyse the behaviour of the binary when functions are called. The -d runs it while the -A performs analysis. We can disassemble main with s main seeks (moves) to main, while pdf stands for Print Disassembly Function (literally just disassembles

```bash
r2 -d -A vuln
```

**Expected:** s main; pdf
...
db 0x080491bb
...
[0x08049172]> pxw @ esp
0xff984af0 0xf7efe000         [...]
...
[0x08049172]> pxw @ esp
0xff984aec  0x080491c0 0xf7efe000 [...]
...
[...]
0x080491b6      054a2e0000     add eax, 0x2e4a
0x080491bb      e8b2ffffff     call sym.unsafe
0x080491c0      90             nop
[...]

### analysis: Analysis (command 2)

The binary has two files - source.c and vuln; the latter is an ELF file, which is the executable format for Linux (it is recommended to follow along with this with a Virtual Machine of your own, preferably Linux). We're gonna use a tool called radare2 to analyse the behaviour of the binary when functions are called. The -d runs it while the -A performs analysis. We can disassemble main with s main seeks (moves) to main, while pdf stands for Print Disassembly Function (literally just disassembles

Documented artifact:
0x080491ab      55             push ebp
0x080491ac      89e5           mov ebp, esp
0x080491ae      83e4f0         and esp, 0xfffffff0
0x080491b1      e80d000000     call sym.__x86.get_pc_thunk.ax
0x080491b6      054a2e0000     add eax, 0x2e4a
0x080491bb      e8b2ffffff     call sym.unsafe
0x080491c0      90             nop
0x080491c1      c9             leave
0x080491c2      c3             ret

**Expected:** s main; pdf
...
db 0x080491bb
...
[0x08049172]> pxw @ esp
0xff984af0 0xf7efe000         [...]
...
[0x08049172]> pxw @ esp
0xff984aec  0x080491c0 0xf7efe000 [...]
...
[...]
0x080491b6      054a2e0000     add eax, 0x2e4a
0x080491bb      e8b2ffffff     call sym.unsafe
0x080491c0      90             nop
[...]

### analysis: Weaknesses

But as we're interested in binary exploitation, let's see how we can possibly break this. First, let's disassemble unsafe and break on the ret instruction; ret is the equivalent of pop eip, which will get the saved return pointer we just analysed on the stack into the eip register. Then let's continue and spam a bunch of characters into the input and see how that could affect it. Now let's read the value at the location the return pointer was at previously, which as we saw was 0xff984aec. Huh? I

**Expected:** [0x08049172]> db 0x080491aa
[0x08049172]> dc
Overflow me
AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
...
[0x080491aa]> pxw @ 0xff984aec
0xff984aec  0x41414141 0x41414141 0x41414141 0x41414141  AAAAAAAAAAAAAAAA
...
[0x080491aa]> ds
[0x41414141]>
...
[0x41414141]> dr eip
0x41414141
...
[0x41414141]> dc
child stopped with signal 11
[+] SIGNAL 11 errno=0 addr=0x41414141 code=1 ret=0

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/stack/introduction.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/introduction.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
