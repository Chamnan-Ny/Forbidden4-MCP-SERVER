# ARMssembly 0

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CCEDED83E7754B39`
> Repository: apoirrier/CTFs-writeups
> Original path: PicoCTF/Reversing/ARMssembly0.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Reversing/ARMssembly0.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

We are given a .S file, which contains assembly code. Here is an excerpt of the code: Well it tells us this is an ARMv8 code, so of course we could reverse it using the specification.

## Concept

Reproduce the documented solution for ARMssembly 0 and recover the flag.

## Objective

Reproduce the documented solution for ARMssembly 0 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

But because I am extremely lazy I prefer to compile the code and just execute it. So I have followed this guide to install a cross-compiler to compile the .S code, then install QEMU to emulate ARM and to be able to run the code. Disclaimer: this does not work on WSL so I had to fire up a VM.* First I need to install tools for cross-compiling: Then I can compile my file: And yeah, I have an ARMv8 binary! If I run file chall I get the answer chall: ELF 64-bit LSB executable, ARM aarch64, version 1

```bash
sudo apt install binutils-aarch64-linux-gnu gcc-aarch64-linux-gnu
```

### exploitation: Solution (command 2)

But because I am extremely lazy I prefer to compile the code and just execute it. So I have followed this guide to install a cross-compiler to compile the .S code, then install QEMU to emulate ARM and to be able to run the code. Disclaimer: this does not work on WSL so I had to fire up a VM.* First I need to install tools for cross-compiling: Then I can compile my file: And yeah, I have an ARMv8 binary! If I run file chall I get the answer chall: ELF 64-bit LSB executable, ARM aarch64, version 1

```bash
aarch64-linux-gnu-as -o chall.o chall.S
aarch64-linux-gnu-gcc -static -o chall chall.o
```

### exploitation: Solution (command 3)

But because I am extremely lazy I prefer to compile the code and just execute it. So I have followed this guide to install a cross-compiler to compile the .S code, then install QEMU to emulate ARM and to be able to run the code. Disclaimer: this does not work on WSL so I had to fire up a VM.* First I need to install tools for cross-compiling: Then I can compile my file: And yeah, I have an ARMv8 binary! If I run file chall I get the answer chall: ELF 64-bit LSB executable, ARM aarch64, version 1

```bash
sudo apt install qemu-user-static
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PicoCTF/Reversing/ARMssembly0.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Reversing/ARMssembly0.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
