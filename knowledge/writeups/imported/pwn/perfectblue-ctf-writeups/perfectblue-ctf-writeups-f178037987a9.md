# Kid VM Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E84F6156246FD52C`
> Repository: perfectblue/ctf-writeups
> Original path: 2018/RealWorldCTF-2018/kidvm.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/RealWorldCTF-2018/kidvm.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `heap_exploitation`
**Platform:** 2018
**Difficulty:** 

## Description

In this challenge, we were given a binary and a libc. Running the binary, we see: What is KVM? KVM is a kernel-based virtual machine. Installing kvm on linux and running the binary again, we then see:

## Concept

Now lets dive into the binary. Disassembling the main, we can see that it sets up a KVM by opening a file descriptor to /dev/kvm. It then mmaps a segment, and then copies the data at offset 0x18e0 in the binary to that section. Afterwards, it runs inside a loop that performs different actiosn based on the data inside the VCPU memory section, presumably registers or shared data between the host and the kernel vm. These actions include: printing a character from the VCPU, reading a character to the VCPU, alloc host memory, update host memory, free host memory, and exitting. Looking at the big picture, it seems that the host is communication with the guest (kvm) through the VCPU memory page, an

## Objective

Reproduce the documented solution for Kid VM Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Recon

## Tools

python, pwntools, file

## Phases

### recon: Recon

In this challenge, we were given a binary and a libc. Running the binary, we see: What is KVM? KVM is a kernel-based virtual machine. Installing kvm on linux and running the binary again, we then see:

Documented artifact:
Welcome to the Virtual World Memory Management!
What do you want to do?
1.Alloc memory
2.Update memory
3.Free memory
4.Alloc host memory
5.Update host memory
6.Free host memory
7.Exit
Your choice:

**Expected:** Open /dev/kvm failed!
: No such file or directory

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2018/RealWorldCTF-2018/kidvm.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2018/RealWorldCTF-2018/kidvm.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
