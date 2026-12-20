# Imported HTML

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09ADEF5574475786`
> Repository: siunam321/CTF-Writeups
> Original path: TryHackMe/Dear-QA/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Dear-QA/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** TryHackMe
**Difficulty:** 

## Description

Are you able to solve this challenge involving reverse engineering and exploit development? Difficulty: Easy Overall difficulty for me: Easy Initial foothold: Easy Privilege escalation: N/A

## Concept

Are you able to solve this challenge involving reverse engineering and exploit development? Difficulty: Easy Overall difficulty for me: Easy Initial foothold: Easy Privilege escalation: N/A

## Objective

Reproduce the documented solution for Imported HTML and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, python, pwntools, gdb, checksec, file, wireshark, tcpdump

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Dear_QA]
└─# file DearQA.DearQA 
DearQA.DearQA: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, for GNU/Linux 2.6.32, BuildID[sha1]=8dae71dcf7b3fe612fe9f7a4d0fa068ff3fc93bd, not stripped

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Dear_QA]
└─# checksec DearQA.DearQA 
[*] '/root/ctf/thm/ctf/Dear_QA/DearQA.DearQA'
 Arch: amd64-64-little
 RELRO: No RELRO
 Stack: No canary found
 NX: NX disabled
 PIE: No PIE (0x400000)
 RWX: Has RWX segments

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** ┌──(root🌸siunam)-[~/ctf/thm/ctf/Dear_QA]
└─# /opt/Cutter-v2.0.5-x64.Linux.AppImage DearQA.DearQA

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```c
#include

int32_t main (void) {
 const char * var_20h;
 puts ("Welcome dearQA");
 puts ("I am sysadmin, i am new in developing");
 eax = 0;
 printf ("What's your name: ");
 rax = *(stdout);
 rdi = *(stdout);
 fflush ();
 rax = &var_20h;
 rsi = rax;
 edi = 0x400851;
 eax = 0;
 isoc99_scanf ();
 rax = &var_20h;
 rsi = rax;
 eax = 0;
 printf ("Hello: %s\n");
 eax = 0;
 return rax;
}
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```c
#include

int64_t vuln (void) {
 puts ("Congratulations!");
 puts ("You have entered in the secret function!");
 rax = *(stdout);
 rdi = *(stdout);
 fflush ();
 edx = 0;
 esi = 0;
 edi = "/bin/bash";
 execve ();
 return rax;
}
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
┌──(root🌸siunam)-[~/ctf/thm/ctf/Dear_QA]
└─# ./DearQA.DearQA 
Welcome dearQA
I am sysadmin, i am new in developing
What's your name: AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
Hello: AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
zsh: segmentation fault ./DearQA.DearQA

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `TryHackMe/Dear-QA/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/TryHackMe/Dear-QA/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
