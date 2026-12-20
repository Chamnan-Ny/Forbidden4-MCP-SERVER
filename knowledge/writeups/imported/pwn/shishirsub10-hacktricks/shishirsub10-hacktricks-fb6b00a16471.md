# PwnTools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D00726588857D91`
> Repository: shishirsub10/hacktricks
> Original path: binary-exploitation/basic-stack-binary-exploitation-methodology/tools/pwntools.md
> Source: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/basic-stack-binary-exploitation-methodology/tools/pwntools.md
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `shellcode`
**Platform:** Unknown
**Difficulty:** 

## Description

Get opcodes from line or file. Can select: output type (raw,hex,string,elf) output file context (16,32,64,linux,windows...) avoid bytes (new lines, null, a list) select encoder debug shellcode using gdb run the output

## Concept

Get opcodes from line or file. Can select: output type (raw,hex,string,elf) output file context (16,32,64,linux,windows...) avoid bytes (new lines, null, a list) select encoder debug shellcode using gdb run the output

## Objective

Reproduce the documented solution for PwnTools and recover the flag.

## Prerequisites

- Install: pip3 install pwntools

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Pwn asm
- Pwn checksec
- Pwn cyclic
- Pwn debug

## Tools

python, pwntools, gdb, checksec, file

## Phases

### analysis: Pwn asm

Get opcodes from line or file. Can select: output type (raw,hex,string,elf) output file context (16,32,64,linux,windows...) avoid bytes (new lines, null, a list) select encoder debug shellcode using gdb run the output

Documented artifact:
pwn asm "jmp esp" 
pwn asm -i

**Expected:** output type (raw,hex,string,elf) output file context (16,32,64,linux,windows.

### analysis: **Pwn checksec**

Checksec script

Documented artifact:
pwn checksec

### analysis: Pwn cyclic

Get a pattern Can select: The used alphabet (lowercase chars by default) Length of uniq pattern (default 4) context (16,32,64,linux,windows...) Take the offset (-l)

**Expected:** pwn cyclic 3000
pwn cyclic -l faad

### analysis: Pwn debug

Attach GDB to a process Can select: By executable, by name or by pid context (16,32,64,linux,windows...) gdbscript to execute sysrootpath

**Expected:** pwn debug --exec /bin/bash
pwn debug --pid 1234
pwn debug --process bash

### analysis: Pwn disablenx

Disable nx of a binary

Documented artifact:
pwn disablenx

### analysis: Pwn disasm

Disas hex opcodes Can select: context (16,32,64,linux,windows...) base addres color(default)/no color

**Expected:** pwn disasm ffe4

### analysis: Pwn elfdiff

Print differences between 2 fiels

Documented artifact:
pwn elfdiff

### analysis: Pwn hex

Get hexadecimal representation

```bash
pwn hex hola #Get hex of "hola" ascii
```

### analysis: Pwn phd

Get hexdump Can select: Number of bytes to show Number of bytes per line highlight byte Skip bytes at beginning

Documented artifact:
pwn phd

### exploitation: Pwn shellcraft

Get shellcodes Can select: shellcode and arguments for the shellcode Out file output format debug (attach dbg to shellcode) before (debug trap before code) after avoid using opcodes (default: not null and new line) Run the shellcode Color/no color list syscalls list possible shellcodes Generate ELF as a shared library

Documented artifact:
pwn shellcraft -l #List shellcodes 
pwn shellcraft -l amd #Shellcode with amd in the name
pwn shellcraft -f hex amd64.linux.sh #Create in C and run
pwn shellcraft -r amd64.linux.sh #Run to test. Get shell 
pwn shellcraft .r amd64.linux.bindsh 9095 #Bind SH to port

### analysis: Pwn template

Get a python template Can select: host, port, user, pass, path and quiet

**Expected:** pwn template

### analysis: Pwn unhex

From hex to string

**Expected:** pwn unhex 686f6c61

## Source

- Repository: `shishirsub10/hacktricks`
- Path: `binary-exploitation/basic-stack-binary-exploitation-methodology/tools/pwntools.md`
- Commit: `fcad8c5032a6cd8acbc7efe7ec98c91c36953915`
- URL: https://github.com/shishirsub10/hacktricks/blob/fcad8c5032a6cd8acbc7efe7ec98c91c36953915/binary-exploitation/basic-stack-binary-exploitation-methodology/tools/pwntools.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
