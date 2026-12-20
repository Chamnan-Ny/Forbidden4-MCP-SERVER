# Me Me

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-018CACFBD017F9D9`
> Repository: apoirrier/CTFs-writeups
> Original path: Dawg2020/Misc/MeMe.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/Dawg2020/Misc/MeMe.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Dawg 2020
**Difficulty:** 

## Description

You, you want to solve this? Attached is a file without extension named enc.

## Concept

Reproduce the documented solution for Me Me and recover the flag.

## Objective

Reproduce the documented solution for Me Me and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, file

## Phases

### exploitation: Solution

file enc tells us the file is simple ASCII text. Let's have a look at it with cat enc. It seems that the first column of the file is missing as we don't have the b in begin nor the e in end. We Google the first line and find this is a uuencoded file. Let's look in detail at the specification. To encode a text from ASCII to uuencode: group bytes 3 by 3 convert them to binary (24 bits) split those 24 bits into 4 groups of 6 bits each add 32 to each value output the ASCII of those numbers. So 4 cha

Documented artifact:
egin 664 uhuh
B5!.1PT*&@H````-24A$4@```,@```#?"`8```"SBYR]`````7-21T(`KLXY0'+D\$$ND!PY?)`+)$<.'^0"R9'#![E`<N3P02Z0
'#E\D`LD1PX?Y`+)D<,32OT?.O_;P\N2STP`````245.1*Y"8((`

nd

**Expected:** output the ASCII of those numbers.

### exploitation: Solution (command 2)

file enc tells us the file is simple ASCII text. Let's have a look at it with cat enc. It seems that the first column of the file is missing as we don't have the b in begin nor the e in end. We Google the first line and find this is a uuencoded file. Let's look in detail at the specification. To encode a text from ASCII to uuencode: group bytes 3 by 3 convert them to binary (24 bits) split those 24 bits into 4 groups of 6 bits each add 32 to each value output the ASCII of those numbers. So 4 cha

Documented artifact:

**Expected:** output the ASCII of those numbers.

### exploitation: Solution (command 3)

file enc tells us the file is simple ASCII text. Let's have a look at it with cat enc. It seems that the first column of the file is missing as we don't have the b in begin nor the e in end. We Google the first line and find this is a uuencoded file. Let's look in detail at the specification. To encode a text from ASCII to uuencode: group bytes 3 by 3 convert them to binary (24 bits) split those 24 bits into 4 groups of 6 bits each add 32 to each value output the ASCII of those numbers. So 4 cha

```python
import uu
uu.decode('enc_filled', 'enc_decoded')
```

**Expected:** output the ASCII of those numbers.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `Dawg2020/Misc/MeMe.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/Dawg2020/Misc/MeMe.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
