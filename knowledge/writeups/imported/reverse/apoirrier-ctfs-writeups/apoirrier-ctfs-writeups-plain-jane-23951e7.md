# Plain Jane

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0D40062D36600D64`
> Repository: apoirrier/CTFs-writeups
> Original path: AUCTF2020/Reversing/PlainJane.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Reversing/PlainJane.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `dynamic_analysis`
**Platform:** AUCTF 2020
**Difficulty:** 

## Description

I'm learning assembly. Think you can figure out what this program returns? Note: Not standard flag format. Please provide either the unsigned decimal equivalent or hexadecimal equivalent. The following .sfile is given:

## Concept

Reproduce the documented solution for Plain Jane and recover the flag.

## Objective

Reproduce the documented solution for Plain Jane and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

gdb, file

## Phases

### exploitation: Solution

If we quickly read the main function, we see that computations are performed, saved into -12[rbp] and then the function returns 0. The value in -12[rbp] is what we're looking for. Because I'm lazy, instead of reversing the code I just compile it and execute it. Then I use gdb to read the value. Flag: 28623

```bash
gcc -c plain_jane.s -o plain_jane.o
gcc plain_jane.o -o plain_jane
```

**Expected:** we see that computations are performed, saved into -12[rbp] and then the function returns 0.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AUCTF2020/Reversing/PlainJane.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AUCTF2020/Reversing/PlainJane.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
