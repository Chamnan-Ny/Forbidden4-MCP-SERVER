# HumanTwo (malware, 1141 solves, 50 points)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A9A02B2A435F1688`
> Repository: JoanneBiltz/CTF-Writeups
> Original path: temp/malware_human_two/README.md
> Source: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/malware_human_two/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

The download is huge and contains MANY files with a hash name. There are only write and execute permissions on the files so you can't cat anything. Tried giving read permission but still can't cat. Using diff on a few files shows one line that is different for each file, if (!String.Equals(pass, "978c61df-8806-4ce1-a25a-60290af8265c")), with the value being different for each one. Used grep on all files to look at those particular lines and just din't see anything "odd". I was at a stand still so I re-downloaded the zip file and tried again. This time I get one line that is much longer than the rest. 666c6167-7b36-6365-3666-366131356464"+"64623065-6262-3333-3262-666166326230"+"62383564-317d-

## Concept

The download is huge and contains MANY files with a hash name. There are only write and execute permissions on the files so you can't cat anything. Tried giving read permission but still can't cat. Using diff on a few files shows one line that is different for each file, if (!String.Equals(pass, "978c61df-8806-4ce1-a25a-60290af8265c")), with the value being different for each one. Used grep on all files to look at those particular lines and just din't see anything "odd". I was at a stand still so I re-downloaded the zip file and tried again. This time I get one line that is much longer than the rest. 666c6167-7b36-6365-3666-366131356464"+"64623065-6262-3333-3262-666166326230"+"62383564-317d-

## Objective

Reproduce the documented solution for HumanTwo (malware, 1141 solves, 50 points) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, cyberchef

## Phases

### exploitation: Solution

The download is huge and contains MANY files with a hash name. There are only write and execute permissions on the files so you can't cat anything. Tried giving read permission but still can't cat. Using diff on a few files shows one line that is different for each file, if (!String.Equals(pass, "978c61df-8806-4ce1-a25a-60290af8265c")), with the value being different for each one. Used grep on all files to look at those particular lines and just din't see anything "odd". I was at a stand still s

**Expected:** shows one line that is different for each file, if (!String.

## Source

- Repository: `JoanneBiltz/CTF-Writeups`
- Path: `temp/malware_human_two/README.md`
- Commit: `e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c`
- URL: https://github.com/JoanneBiltz/CTF-Writeups/blob/e31e2bc42087a4887929291f1e6dbcc2c3ed5b4c/temp/malware_human_two/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
