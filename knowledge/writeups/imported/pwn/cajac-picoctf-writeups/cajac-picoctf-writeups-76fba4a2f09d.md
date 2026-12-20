# Quizploit

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EA0E74791DF35FC`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2026/Binary_Exploitation/Quizploit.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/Binary_Exploitation/Quizploit.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `buffer_overflow`
**Platform:** picoCTF
**Difficulty:** easy

## Description

Challenge link: https://learn.cylabacademy.org/library/727

## Concept

Challenge link: https://learn.cylabacademy.org/library/727

## Objective

Reproduce the documented solution for Quizploit and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Analyse the C file
- Analyse the C file (command 2)
- Analyse the binary

## Tools

netcat, python, pwntools, gdb, checksec, objdump, file

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/727

**Expected:** Level: Easy
Tags: Binary Exploitation, picoCTF 2026
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: Darkraicg492

Description:
Solve the quiz.

Download the source code to answer questions here.
Download the binary to answer questions here.

Connect with the challenge instance here: nc xebec.cylabacademy.net 12053
 
Hints:
1. Analyze the source code and binary to answer the questions.
2. Answering all 13 questions correctly gives you the flag.

### analysis: Analyse the C file

We start by analysing the C source code. Here we see the following: Main calls the vulnerable function vuln Vuln reads 0x90 bytes of input into a 0x15 bytes large buffer that might overflow. We want the call the win function which will print the flag for us. We can overwrite 0x7b bytes of data.

```c
#include 
#include 

/*
This is not the challenge, just a template to answer the questions.
To get the flag, answer all the questions. 
There are no bugs in the quiz.
There are 0xD questions in total.

*/

void win(){
        system("cat flag.txt");
}

void vuln(){
        char buffer[0x15] = {0};
        fprintf(stdout, "\nEnter payload: ");
        fgets(buffer, 0x90, stdin);
}

void main(){
        vuln();
}
```

**Expected:** we see the following: Main calls the vulnerable function vuln Vuln reads 0x90 bytes of input into a 0x15 bytes large buffer that might overflow.

### analysis: Analyse the C file (command 2)

We start by analysing the C source code. Here we see the following: Main calls the vulnerable function vuln Vuln reads 0x90 bytes of input into a 0x15 bytes large buffer that might overflow. We want the call the win function which will print the flag for us. We can overwrite 0x7b bytes of data.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/Binary_Exploitation/Quizploit]
└─$ python -c 'print(hex(0x90 - 0x15))'
0x7b
```

**Expected:** we see the following: Main calls the vulnerable function vuln Vuln reads 0x90 bytes of input into a 0x15 bytes large buffer that might overflow.

### analysis: Analyse the binary

Next, we analyse the binary. Here we see the following: The binary is 64-bit The binary is dynamically linked and not stripped NX is enabled

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/Binary_Exploitation/Quizploit]
└─$ file vuln
vuln: ELF 64-bit LSB executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=27b9eb7d3cde9a2971125ec5404e88507efcac02, for GNU/Linux 3.2.0, not stripped

┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/Binary_Exploitation/Quizploit]
└─$ checksec --file=vuln
RELRO           STACK CANARY      NX            PIE             RPATH      RUNPATH      Symbols         FORTIFY Fortified       Fortifiable     FILE
Partial RELRO   No canary found   NX enabled    No PIE          No RPATH   No RUNPATH   40 Symbols        No    0               1               vuln
```

### analysis: Get win function offset

We can get the win function offset with objdump:

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/Binary_Exploitation/Quizploit]
└─$ objdump -t vuln | grep win
0000000000401176 g     F .text  0000000000000015              win
```

### analysis: Connect and answer questions

With this analysis done we can start answering the questions.

**Expected:** ┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2026/Binary_Exploitation/Quizploit]
└─$ nc xebec.cylabacademy.net 12053

========================================================================================================= 
                                   ELF BINARY ANALYSIS QUIZ 
========================================================================================================= 
 

◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉◉
◉                                                                                                       ◉
◉  This is a simple questionnaire to analyze the binary characteristics.                                ◉
◉                                                                                                       ◉
◉  When compiling C/C++ source code in Linux, an ELF (Executable and Linkable Format) file is           ◉
◉  created. The flags added when compiling can affect the binary in various ways

### flag_recovery: Get the flag

Finally, with all questions answered we get the flag. For additional information, please see the references below.

```bash
=========================================================================================================
QUIZ COMPLETE!
=========================================================================================================

🎉 PERFECT SCORE! 🎉
You got 13/13 questions correct!

Flag: academy{}

=========================================================================================================
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2026/Binary_Exploitation/Quizploit.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2026/Binary_Exploitation/Quizploit.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
