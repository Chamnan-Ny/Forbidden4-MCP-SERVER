# risky (rev 300)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7DC45F258F4CEEFB`
> Repository: pwning/public-writeup
> Original path: hitcon2015/rev300-risky/writeup.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/rev300-risky/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Hitcon 2015
**Difficulty:** 

## Description

The given binary was a RISC-V ELF program that prompts for the correct code. When the correct code is given, the flag is generated and displayed. We couldn't run the binary, so everything was done statically. We first started by obtaining and building the toolchain for RISC-V system. You can follow these instructions to easily set it up. With the tools in our hands, we opened up the binary with objdump (output). The program expected 5 groups of 4 letters, separated by dashes (i.e. XXXX-XXXX-XXXX-XXXX-XXXX). Only uppercase alphabets and numbers were allowed. Then, it uses each group of 4 letters as DWORD to do various checks on. The structure is similar to a traditional keygenme's, where you

## Concept

The given binary was a RISC-V ELF program that prompts for the correct code. When the correct code is given, the flag is generated and displayed. We couldn't run the binary, so everything was done statically. We first started by obtaining and building the toolchain for RISC-V system. You can follow these instructions to easily set it up. With the tools in our hands, we opened up the binary with objdump (output). The program expected 5 groups of 4 letters, separated by dashes (i.e. XXXX-XXXX-XXXX-XXXX-XXXX). Only uppercase alphabets and numbers were allowed. Then, it uses each group of 4 letters as DWORD to do various checks on. The structure is similar to a traditional keygenme's, where you

## Objective

Reproduce the documented solution for risky (rev 300) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

objdump, z3

## Phases

### exploitation: Solution

We will denote each of the group of letters by the register that contains their value: s3, s2, s1, s5, and s0, respectively. As we read the code, we lay out the equations with these DWORDs as variables: s1*s5 + s3*s2 + s0 == 0x181A9C5F s3*s1 + s2 + s0 == 0x2DEACCCB s2+s3+s1+s5+s0 == 0x8E2F6780 (s1+s2+s0) * (s3+s5) == 0xB3DA7B5F s1+s2+s0 == 0xE3B0CDEF s3*s0 == 0x4978D844 s2*s1 == 0x9BCD30DE (s2*s1) * (s1*s5) * s0 == 0x41C7A3A0 s1*s5 == 0x313AC784 Then, we run z3 to get the correct code: KTIY-ML5M

## Source

- Repository: `pwning/public-writeup`
- Path: `hitcon2015/rev300-risky/writeup.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/hitcon2015/rev300-risky/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
