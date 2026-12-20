# IOLI crackme0x02

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-02168E1ACFF1209A`
> Repository: gabimarti/crackmes-solutions
> Original path: ioli/b1h0-ioli-crackme0x02.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x02.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download crackme0x02.exe from this link. To analyze this crackme I will use static analysis with Ghidra and dynamic with x64dbg to be able to follow up on the operations and values in memory.

## Concept

In this case we see that the password is not so easily visible, because after asking for the password, different operations are performed with memory values to obtain the final value with which the final comparison is made. A sum is made with the values 0x5a and 0x1ec and then multiplied by it to arrive at the password we need. Although it is true that if we help ourselves with the decompiler, it simplifies all these calculations, leaving us the evidence of the final value sought, which is 0x52b24 = 338724 dec. However, we will also do the dynamic analysis to see how we get to this value.

## Objective

Reproduce the documented solution for IOLI crackme0x02 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis
- x64dbg analysis

## Tools

ghidra, x64dbg

## Phases

### analysis: Ghidra analysis

In this case we see that the password is not so easily visible, because after asking for the password, different operations are performed with memory values to obtain the final value with which the final comparison is made. A sum is made with the values 0x5a and 0x1ec and then multiplied by it to arrive at the password we need. Although it is true that if we help ourselves with the decompiler, it simplifies all these calculations, leaving us the evidence of the final value sought, which is 0x52b

**Expected:** we see that the password is not so easily visible, because after asking for the password, different operations are performed with memory values to obtain the final value with which the final comparison is made.

### analysis: x64dbg analysis

And here we have the dynamic analysis of this process. Let's see what it does. After entering the user password, a series of operations are performed with some values. Values 0x5A (90 dec) and 0x1EC (492 dec) are first stored on the stack. These values are added together, obtaining the value 0x246 (582 dec). Then this value is multiplied by it, which amounts to squaring it, and we obtain the value 0x52b24 (338724 dec). This last value is the one that is compared with the password entered by the

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `ioli/b1h0-ioli-crackme0x02.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/ioli/b1h0-ioli-crackme0x02.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
