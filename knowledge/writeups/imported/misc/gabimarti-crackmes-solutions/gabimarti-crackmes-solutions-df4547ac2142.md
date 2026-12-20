# BinaryNewbie Small Keygenme

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A19D195332BC5BD8`
> Repository: gabimarti/crackmes-solutions
> Original path: crackmes.one/BinaryNewbie-Small_Keygenme/b1h0-BinaryNewbie-Small_Keygenme.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/crackmes.one/BinaryNewbie-Small_Keygenme/b1h0-BinaryNewbie-Small_Keygenme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download Small Keygenme from this link. The author informs us of this within a README: Hello buddy !!!! An easy keygenme challenge. Read the [SPECS] Have fun. Binary Newbie. [SPECS] Assembled with nasm; Stripped; 64-bits elf file, tested in ubuntu 18.04 LTS; Any kind of patch is forbidden; Obfuscation: 0; anti-debug/anti-disassembly tricks: 0; Goals - Understand how it works, write a keygen, and finally, write a solution; Target - Beginners. PS: If you have any doubt or any question about the challenge, feel free to call me in Discord or send an email to: vitor.oliveira.24.24@gmail.com

## Concept

We have here an executable in ELF format compiled for 64 bits. We see that it uses the SYSCALL and to identify the functions we can start from this website: https://filippo.io/linux-syscall-table/ that offers us the reference for 64 bits. Analyzing the entry point, we identify the first function that prints the texts on the screen and rename it to clarify the code. Next, we identify the function expected to enter the serial number. We continue to identify small pieces of code and functions and give them names. In this case, the exit to the system. So, after having renamed some functions and commenting on some operations, we have the entry point (which is the main function of the program) as

## Objective

Reproduce the documented solution for BinaryNewbie Small Keygenme and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra's static analysis

## Tools

file, ghidra

## Phases

### analysis: Ghidra's static analysis

We have here an executable in ELF format compiled for 64 bits. We see that it uses the SYSCALL and to identify the functions we can start from this website: https://filippo.io/linux-syscall-table/ that offers us the reference for 64 bits. Analyzing the entry point, we identify the first function that prints the texts on the screen and rename it to clarify the code. Next, we identify the function expected to enter the serial number. We continue to identify small pieces of code and functions and g

**Expected:** We see that it uses the SYSCALL and to identify the functions we can start from this website: https://filippo.

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `crackmes.one/BinaryNewbie-Small_Keygenme/b1h0-BinaryNewbie-Small_Keygenme.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/crackmes.one/BinaryNewbie-Small_Keygenme/b1h0-BinaryNewbie-Small_Keygenme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
