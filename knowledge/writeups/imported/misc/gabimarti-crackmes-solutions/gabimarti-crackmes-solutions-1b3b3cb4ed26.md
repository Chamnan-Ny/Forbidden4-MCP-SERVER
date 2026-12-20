# Crackme Roca by Flamer

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6437E049E0ADBC52`
> Repository: gabimarti/crackmes-solutions
> Original path: UnderC0de/UnderC0de_Crackme_Roca/b1h0-Crackme_Roca.md
> Source: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/UnderC0de/UnderC0de_Crackme_Roca/b1h0-Crackme_Roca.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

You can download CrackMe_Roca from this link. The first step, as always, analyze it with different antivirus engines to see what they tell us. Surely it is not malicious, but we can see that the techniques used in the CrackMe make the alarms of some antivirus. To analyze this file I have used Ghidra and x64dbg, simply by trying both tools and seeing the differences. It is good to contrast and train in both dynamic and static.

## Concept

After doing a first analysis we see that the code simply asks us for a serial number (or password) and that to check if it is correct it does a series of operations and calculations, probably because the serial number is encrypted in memory. And finally make a single comparison to find out if the serial number is correct. It is at this point where we will focus and observe in the next section what value is obtained in the comparison.

## Objective

Reproduce the documented solution for Crackme Roca by Flamer and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Ghidra analysis
- x64dbg analysis

## Tools

file, ghidra, x64dbg

## Phases

### analysis: Ghidra analysis

After doing a first analysis we see that the code simply asks us for a serial number (or password) and that to check if it is correct it does a series of operations and calculations, probably because the serial number is encrypted in memory. And finally make a single comparison to find out if the serial number is correct. It is at this point where we will focus and observe in the next section what value is obtained in the comparison.

**Expected:** we see that the code simply asks us for a serial number (or password) and that to check if it is correct it does a series of operations and calculations, probably because the serial number is encrypted in memory.

### analysis: x64dbg analysis

Initially we check that the password must be exactly 10 characters long, as this is the first check that is made. Once the password length has been verified. To continue verifying the different verifications I start from a specific pattern to be able to identify the password in memory, for example: "ABCDEFGHIJ". The next point checks the second and sixth characters that have to be greater than "5" in the first case, and less than "5" in the second case. Now it does another operation to verify th

## Source

- Repository: `gabimarti/crackmes-solutions`
- Path: `UnderC0de/UnderC0de_Crackme_Roca/b1h0-Crackme_Roca.md`
- Commit: `a11f6d42331a0861e27b591b2ee9632c71f94ead`
- URL: https://github.com/gabimarti/crackmes-solutions/blob/a11f6d42331a0861e27b591b2ee9632c71f94ead/UnderC0de/UnderC0de_Crackme_Roca/b1h0-Crackme_Roca.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
