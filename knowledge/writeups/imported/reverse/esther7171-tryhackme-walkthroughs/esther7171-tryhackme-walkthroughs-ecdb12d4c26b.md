# 0x41haz - TryHackMe writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BA16EF97638104D`
> Repository: Esther7171/TryHackMe-Walkthroughs
> Original path: Room/0x41haz/readme.md
> Source: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/0x41haz/readme.md
> License: BSD
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

In this challenge, you are asked to solve a simple reversing solution. Download and analyze the binary to discover the password. There may be anti-reversing measures in place!

## Concept

In this challenge, you are asked to solve a simple reversing solution. Download and analyze the binary to discover the password. There may be anti-reversing measures in place!

## Objective

Reproduce the documented solution for 0x41haz - TryHackMe writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What is the password?
- Downloading the Binary
- Fixing the Binary Header
- Executing the Program

## Tools

file, radare2, git

## Phases

### analysis: What is the password?

Perform the documented What is the password? step.

Documented artifact:
<REDACTED_FLAG>

### analysis: Downloading the Binary

To get started with 0x41haz, I first downloaded the task file directly from the room. This can be done by clicking the blue download button provided in Task 1. Once the file was on my system, the first thing I did was identify what kind of binary I was dealing with. For that, I used the file command, which gives a quick overview of the executable format. At this point, it was clear that the file was an ELF 64-bit binary. However, the output also showed something unusual: MSB *unknown arch 0x3e00

**Expected:** ~$ file 0x41haz-1640335532346.0x41haz 
0x41haz-1640335532346.0x41haz: ELF 64-bit MSB *unknown arch 0x3e00* (SYSV)

### analysis: Fixing the Binary Header

The issue turned out to be related to the ELF header. With some quick research and reference material, I found that the problem could be resolved by patching the sixth byte in the file header. Specifically, changing its value from 0x02 to 0x01. To do this, I opened the binary using a hex editor. I navigated to the sixth byte and modified it accordingly. After making the change, I ran the file command again to verify whether the binary was now recognized correctly. The output now looked clean. Th

Documented artifact:
~$ file 0x41haz-1640335532346.0x41haz 
0x41haz-1640335532346.0x41haz: ELF 64-bit LSB pie executable, x86-64, version 1 (SYSV), dynamically linked, interpreter /lib64/ld-linux-x86-64.so.2, BuildID[sha1]=6c9f2e85b64d4f12b91136ffb8e4c038f1dc6dcd, for GNU/Linux 3.2.0, stripped

**Expected:** hexedit 0x41haz-1640335532346.0x41haz

### analysis: Executing the Program

With the header fixed, I copied the binary to a simpler name, granted execution permissions, and ran it. At runtime, the program prompted me for a password. That confirmed this was a straightforward reversing challenge, so the next step was to analyze the binary to understand how the password check was implemented.

**Expected:** ~$ cp 0x41haz-1640335532346.0x41haz testbinary
~$ chmod +x testbinary
~$ ./testbinary

### analysis: Reversing with Radare2

For analysis, I used radare2, a command-line reverse engineering framework that I personally find efficient for quick static analysis. Installation was done as follows: Once installed, I loaded the binary into radare2. The first command I ran was a full analysis pass. After analysis completed, I navigated to the main function. From there, I disassembled the function to inspect its logic. While reviewing the disassembly, a string pattern stood out during the password comparison logic.

```bash
git clone https://github.com/radareorg/radare2
radare2/sys/install.sh
```

**Expected:** aaa
...
s main
...
pdf
...
2@@25$gfsT&@L

### analysis: What is the password?

Perform the documented What is the password? step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Esther7171/TryHackMe-Walkthroughs`
- Path: `Room/0x41haz/readme.md`
- Commit: `138c0c2c34de41237df1170ed20b355e15193173`
- URL: https://github.com/Esther7171/TryHackMe-Walkthroughs/blob/138c0c2c34de41237df1170ed20b355e15193173/Room/0x41haz/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
