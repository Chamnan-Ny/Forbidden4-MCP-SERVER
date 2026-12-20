# flag exploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3B9F51F07077EB4A`
> Repository: junhoyeo/WriteUps
> Original path: pwnable.kr/004. flag/README.md
> Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/pwnable.kr/004.%20flag/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for flag exploit.

## Concept

Reproduce the documented solution for flag exploit and recover the flag.

## Objective

Reproduce the documented solution for flag exploit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, john, ida

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** ⚙ junhoyeo@Macbookui-MacBook-Pro  ~/Documents/pwnable.kr/4. flag   master ●  python3 exploit.py3
[*] '/Users/junhoyeo/Documents/pwnable.kr/4. flag/flag'
    Arch:     amd64-64-little
    RELRO:    No RELRO
    Stack:    No canary found
    NX:       NX disabled
    PIE:      No PIE
    Packer:   Packed with UPX
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2017
UPX 3.94        Markus Oberhumer, Laszlo Molnar & John Reiser   May 12th 2017

        File size         Ratio      Format      Name
   --------------------   ------   -----------   -----------
    883745 <-    335288   37.94%   linux/amd64   flag

Unpacked 1 file.
[*] Unpacked ./flag
[*] '/Users/junhoyeo/Documents/pwnable.kr/4. flag/flag'
    Arch:     amd64-64-little
    RELRO:    Partial RELRO
    Stack:    No canary found
    NX:       NX enabled
    PIE:      No PIE
[*] function main at : 0x401164
[*]    0:   55                      push   ebp
       1:   48                      dec    eax
       2:   89 e5                   mov    ebp,esp
       4:   48                      dec    eax
       5:   83 ec 10                sub    esp,0x10
       8:   bf 58 66 49

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
⚙ junhoyeo@Macbookui-MacBook-Pro  ~/Documents/pwnable.kr/4. flag   master ●  upx -d ./flag
                       Ultimate Packer for eXecutables
                          Copyright (C) 1996 - 2017
UPX 3.94        Markus Oberhumer, Laszlo Molnar & John Reiser   May 12th 2017

        File size         Ratio      Format      Name
   --------------------   ------   -----------   -----------
    883745 <-    335288   37.94%   linux/amd64   flag

Unpacked 1 file.

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
int __cdecl main(int argc, const char **argv, const char **envp)
{
  char *dest; // ST08_8

  puts("I will malloc() and strcpy the flag there. take it.", argv, envp);
  dest = (char *)malloc(100LL);
  strcpy(dest, flag);
  return 0;
}

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
.data:00000000006C2070                 public flag
.data:00000000006C2070 ; char *flag
.data:00000000006C2070 flag            dq offset aUpxSoundsLikeA
.data:00000000006C2070                                         ; DATA XREF: main+20↑r
.data:00000000006C2070                                         ; "UPX...? sounds like a delivery service "...
.data:00000000006C2078                 align 20h

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** .rodata:0000000000496628 aUpxSoundsLikeA db 'UPX...? sounds like a delivery service :)',0
.rodata:0000000000496628                                         ; DATA XREF: .data:flag↓o
.rodata:0000000000496652                 align 8

## Source

- Repository: `junhoyeo/WriteUps`
- Path: `pwnable.kr/004. flag/README.md`
- Commit: `afd2e4cc514cf5b82097acc5b35c55cfc99bf937`
- URL: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/pwnable.kr/004.%20flag/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
