# PE Anatomy Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4178D70112DD9D38`
> Repository: joezid/ASCWG-Quals-2022-Writeups
> Original path: PE Anatomy-Medium/PE Anatomy_Writeup.pdf
> Source: https://github.com/joezid/ASCWG-Quals-2022-Writeups/blob/7474634cdfdb96e59597e633e15c1ba09f3be575/PE%20Anatomy-Medium/PE%20Anatomy_Writeup.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Challenge Overview: The challenge goal is to modify the pe header of the Dont_run.bin binary to the right values that is being checked in the PE anatomy executable.

## Concept

Running the anatomy file we will see the message no flag for you so we can open it in IDA to check it. As we can see we have a lot of branches so let’s check the code. The program starts by reading the content of the Dont_run.bin file and saving it to the newly allocated memory lpBuffer. ٍThen it checks the file that was read if it starts with the magic bytes of the PE file “MZ”. Then we have four checks here for some info in the PE file header the time stamp have to be 0x65617379 , Pointer to symbol table have to be 0x6767 ,Number of symbols have to be 0x657A and final the characteristics have to be 0x6e6f Then we have three checks against the values in the optional header Magic have to be

## Objective

Reproduce the documented solution for PE Anatomy Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2: Binary Analysis

## Tools

file

## Phases

### analysis: Step 2: Binary Analysis

Running the anatomy file we will see the message no flag for you so we can open it in IDA to check it. As we can see we have a lot of branches so let’s check the code. The program starts by reading the content of the Dont_run.bin file and saving it to the newly allocated memory lpBuffer. ٍThen it checks the file that was read if it starts with the magic bytes of the PE file “MZ”. Then we have four checks here for some info in the PE file header the time stamp have to be 0x65617379 , Pointer to s

## Source

- Repository: `joezid/ASCWG-Quals-2022-Writeups`
- Path: `PE Anatomy-Medium/PE Anatomy_Writeup.pdf`
- Commit: `7474634cdfdb96e59597e633e15c1ba09f3be575`
- URL: https://github.com/joezid/ASCWG-Quals-2022-Writeups/blob/7474634cdfdb96e59597e633e15c1ba09f3be575/PE%20Anatomy-Medium/PE%20Anatomy_Writeup.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
