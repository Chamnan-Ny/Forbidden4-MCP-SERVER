# PIE

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-509A0848F701E395`
> Repository: ir0nstone/cybersec-notes
> Original path: binexp/stack/pie/README.md
> Source: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/pie/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

PIE stands for Position Independent Executable, which means that every time you run the file it gets loaded into a different memory address. This means you cannot hardcode values such as function addresses and gadget locations without finding out where they are.

## Concept

Luckily, this does _not_ mean it's impossible to exploit. PIE executables are based around relative rather than absolute addresses, meaning that while the locations in memory are fairly random the offsets between different parts of the binary remain constant. For example, if you know that the function main is located 0x128 bytes in memory after the base address of the binary, and you somehow find the location of main, you can simply subtract 0x128 from this to get the base address and from the addresses of everything else.

## Objective

Reproduce the documented solution for PIE and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Exploitation

## Tools

file

## Phases

### analysis: Analysis

Luckily, this does _not_ mean it's impossible to exploit. PIE executables are based around relative rather than absolute addresses, meaning that while the locations in memory are fairly random the offsets between different parts of the binary remain constant. For example, if you know that the function main is located 0x128 bytes in memory after the base address of the binary, and you somehow find the location of main, you can simply subtract 0x128 from this to get the base address and from the a

### exploitation: Exploitation

So, all we need to do is find a _single_ address and PIE is bypassed. Where could we leak this address from? The stack of course! We know that the return pointer is located on the stack - and much like a canary, we can use format string \(or other ways\) to read the value off the stack. The value will always be a static offset away from the binary base, enabling us to completely bypass PIE!

**Expected:** return pointer is located on the stack - and much like a canary, we can use format string \(or other ways\) to read the value off the stack.

## Source

- Repository: `ir0nstone/cybersec-notes`
- Path: `binexp/stack/pie/README.md`
- Commit: `9606cbb4d8cbef2cc7f33cc85e3391d218e576fa`
- URL: https://github.com/ir0nstone/cybersec-notes/blob/9606cbb4d8cbef2cc7f33cc85e3391d218e576fa/binexp/stack/pie/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
