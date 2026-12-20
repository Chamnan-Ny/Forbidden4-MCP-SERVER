# unpacking 101 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49A8EE5FA4149069`
> Repository: joezid/ASCWG-Quals-2022-Writeups
> Original path: Unpacking 101-Easy/unpacking 101_Writeup.pdf
> Source: https://github.com/joezid/ASCWG-Quals-2022-Writeups/blob/7474634cdfdb96e59597e633e15c1ba09f3be575/Unpacking%20101-Easy/unpacking%20101_Writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Author: Yossef Zidan ( @yossefzidann) Challenge Overview: The challenge goal is find the correct input which is the flag.

## Concept

If we checked the PE file in IDA we can notice that the pe file is packed so the easiest way to bypass the unpacking process and go directly to the flag check part is to run the PE and attach it to the process using any debugger. We can see some references to the strings we saw earlier enter the flag ...etc. If we moved to the reference of the strings we can see that the input is being compared to the flag at 0x401174 we can put a breakpoint there and continue the execution.

## Objective

Reproduce the documented solution for unpacking 101 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Binary Analysis

## Tools

strings, file

## Phases

### analysis: Step 2: Binary Analysis

If we checked the PE file in IDA we can notice that the pe file is packed so the easiest way to bypass the unpacking process and go directly to the flag check part is to run the PE and attach it to the process using any debugger. We can see some references to the strings we saw earlier enter the flag ...etc. If we moved to the reference of the strings we can see that the input is being compared to the flag at 0x401174 we can put a breakpoint there and continue the execution.

## Source

- Repository: `joezid/ASCWG-Quals-2022-Writeups`
- Path: `Unpacking 101-Easy/unpacking 101_Writeup.pdf`
- Commit: `7474634cdfdb96e59597e633e15c1ba09f3be575`
- URL: https://github.com/joezid/ASCWG-Quals-2022-Writeups/blob/7474634cdfdb96e59597e633e15c1ba09f3be575/Unpacking%20101-Easy/unpacking%20101_Writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
