# random exploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F0B146713A53862D`
> Repository: junhoyeo/WriteUps
> Original path: pwnable.kr/006. random/README.md
> Source: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/pwnable.kr/006.%20random/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for random exploit.

## Concept

Reproduce the documented solution for random exploit and recover the flag.

## Objective

Reproduce the documented solution for random exploit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

gdb

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
random@ubuntu:~$ gdb -q ./random
Reading symbols from ./random...(no debugging symbols found)...done.
(gdb) disass main
Dump of assembler code for function main:
   0x00000000004005f4 :     push   %rbp
   0x00000000004005f5 :     mov    %rsp,%rbp
   0x00000000004005f8 :     sub    $0x10,%rsp
   0x00000000004005fc :     mov    $0x0,%eax
   0x0000000000400601 :    callq  0x400500 
   0x0000000000400606 :    mov    %eax,-0x4(%rbp)
   0x0000000000400609 :    movl   $0x0,-0x8(%rbp)
   0x0000000000400610 :    mov    $0x400760,%eax
   0x0000000000400615 :    lea    -0x8(%rbp),%rdx
   0x0000000000400619 :    mov    %rdx,%rsi
   0x000000000040061c :    mov    %rax,%rdi
   0x000000000040061f :    mov    $0x0,%eax
---Type  to continue, or q  to quit---q
Quit
(gdb) b *main+18
Breakpoint 1 at 0x400606
(gdb) r
Starting program: /home/random/random

Breakpoint 1, 0x0000000000400606 in main ()
(gdb) info registers
rax            0x6b8b4567       1804289383
rbx            0x0      0
rcx            0x7f900b2e80a4   140256639615140
rdx            0x7f900b2e80a8   140256639615144
rsi            0x7ffd55d36b3c   140726043

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** junhoyeo@Macbookui-MacBook-Pro  ~/Documents/pwnable.kr/6. random   master  python2 exploit.py2
[+] Connecting to pwnable.kr on port 2222: Done
[!] Couldn't check security settings on 'pwnable.kr'
[+] Downloading './random' to 'random': Found '/home/random/random' in ssh cache
[+] Downloading './random.c' to 'random.c': Found '/home/random/random.c' in ssh cache
[*] random : 1804289383
[*] key : 3039230856
[+] Opening new channel: './random': Done
Good!

[*] FLAG : Mommy, I thought libc random is unpredictable...
[*] Closed SSH channel with pwnable.kr

## Source

- Repository: `junhoyeo/WriteUps`
- Path: `pwnable.kr/006. random/README.md`
- Commit: `afd2e4cc514cf5b82097acc5b35c55cfc99bf937`
- URL: https://github.com/junhoyeo/WriteUps/blob/afd2e4cc514cf5b82097acc5b35c55cfc99bf937/pwnable.kr/006.%20random/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
