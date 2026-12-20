# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8F59D8B621CE661`
> Repository: ctfs/write-ups-2014
> Original path: seccon-ctf-2014/shuffle/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/shuffle/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Seccon CTF 2014
**Difficulty:** 

## Description

Public seccon ctf 2014 write-up for Imported HTML.

## Concept

Public seccon ctf 2014 write-up for Imported HTML.

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1

## Tools

gdb, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
file shuffle
shuffle: ELF 32-bit LSB executable, Intel 80386, version 1 (SYSV), dynamically linked (uses shared libs), for GNU/Linux 2.6.24, BuildID[sha1]=0x392b3d943f673207d169fb2c65dc642bdd79679f, not stripped

gdb shuffle

(gdb) disas main
Dump of assembler code for function main:
 0x0804852d : push ebp
 0x0804852e : mov ebp,esp
 0x08048530 : push esi
 0x08048531 : push ebx
 0x08048532 : and esp,0xfffffff0
 0x08048535 : sub esp,0x50
 0x08048538 : mov eax,DWORD PTR [ebp+0xc]
 0x0804853b : mov DWORD PTR [esp+0xc],eax
 0x0804853f : mov eax,gs:0x14
 0x08048545 : mov DWORD PTR [esp+0x4c],eax
 0x08048549 : xor eax,eax
 0x0804854b : mov eax,0x53
 0x08048550 : mov BYTE PTR [esp+0x24],al
 0x08048554 : mov eax,0x45
 0x08048559 : mov BYTE PTR [esp+0x25],al
 0x0804855d : mov eax,0x43
 0x08048562 : mov BYTE PTR [esp+0x26],al
 0x08048566 : mov eax,0x43
 0x0804856b : mov BYTE PTR [esp+0x27],al
 0x0804856f : mov eax,0x4f
 0x08048574 : mov BYTE PTR [esp+0x28],al
 0x08048578 : mov eax,0x4e
 0x0804857d : mov BYTE PTR [esp+0x29],al
 0x08048581 : mov eax,0x7b
 0x08048586 : mov BYTE PTR [esp+0x2a],al
 0x0804858a : mov eax,0x57
 0x0804858f : mov BYTE PTR [esp+0x2b],al
 0x08048593 : mov eax,0x65
 0x08048598 : mov BYTE PTR [esp+0x2c],al
 0x0804859c : mov eax,0x6c
 0x080485a1 : mov BYTE PTR [esp+0x2d],al
 0x080485a5 : mov eax,0x63
 0x080485aa : mov BYTE PTR [esp+0x2e],al
 0x080485ae : mov eax,0x6f
 0x080485b3 : mov BYTE PTR [esp+0x2f],al
 0x080485b7 : mov eax,0x6d
 0x080485bc : mov BYTE PTR [esp+0x30],al
 0x080485c0 : mov eax,0x65
 0x080485c5 : mov BYTE PTR [esp+0x31],al
 0x080485c9 : mov eax,0x20
 0x080485ce : mov BYTE PTR [esp+0x32],al
 0x080485d2 : mov eax,0x74
 0x080485d7 : mov BYTE PTR [esp+0x33],al
 0x080485db : mov eax,0x6f
 0x080485e0 : mov BYTE PTR [esp+0x34],al
 0x080485e4 : mov eax,0x20
 0x080485e9 : mov BYTE PTR [esp+0x35],al
 0x080485ed : mov eax,0x74
 0x080485f2 : mov BYTE PTR [esp+0x36],al
 0x080485f6 : mov eax,0x68
 0x080485fb : mov BYTE PTR [esp+0x37],al
 0x080485ff : mov eax,0x65
 0x08048604 : mov BYTE PTR [esp+0x38],al
 0x08048608 : mov eax,0x20
 0x0804860d : mov BYTE PTR [esp+0x39],al
 0x08048611 : mov eax,0x53
 0x08048616 : mov BYTE PTR [esp+0x3a],al
 0x0804861a : mov eax,0x45
 0x0804861f : mov BYTE PTR [esp+0x3b],al
 0x08048623 : mov eax,0x43
 0x08048628 : mov BYTE PTR [esp+0x3c],al
 0x0804862c : mov eax,0x43
 0x08048631 : mov BYTE PTR [esp+0x3d],al
 0x08048635 : mov eax,0x4f
 0x0804863a : mov BYTE PTR [esp+0x3e],al
 0x0804863e : mov eax,0x4e
 0x08048643 : mov BYTE PTR [esp+0x3f],al
 0x08048647 : mov eax,0x20
 0x0804864c : mov BYTE PTR [esp+0x40],al
 0x08048650 : mov
```

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `seccon-ctf-2014/shuffle/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/seccon-ctf-2014/shuffle/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
