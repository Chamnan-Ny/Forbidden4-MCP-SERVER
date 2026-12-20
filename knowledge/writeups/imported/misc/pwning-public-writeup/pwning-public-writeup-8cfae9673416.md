# birds

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-62CDBF88C507C4D3`
> Repository: pwning/public-writeup
> Original path: twctf2020/birds/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/birds/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

In the beginning, we are given the following text and told that the flag forms a sentence: Each of these numbers appears to be an airline flight number, which Google searches confirm. There isn't much information about each flight, but we do notice a pattern where many of the origin locations match up with destinations of other flights. We then rearrange the flights into chains where the source and destination airports match. Taking the first letter of each gives some fragments of words: Keeping with the theme of flying, we can rearrange (and smoosh two "L"s together) to get the required "sentenece": Finally, since we know that the flag is all capital letters with no spaces as-per the challenge hint, we get:

## Concept

In the beginning, we are given the following text and told that the flag forms a sentence: Each of these numbers appears to be an airline flight number, which Google searches confirm. There isn't much information about each flight, but we do notice a pattern where many of the origin locations match up with destinations of other flights. We then rearrange the flights into chains where the source and destination airports match. Taking the first letter of each gives some fragments of words: Keeping with the theme of flying, we can rearrange (and smoosh two "L"s together) to get the required "sentenece": Finally, since we know that the flag is all capital letters with no spaces as-per the challenge hint, we get:

## Objective

Reproduce the documented solution for birds and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
BC552
AC849
JL106
PQ448
JL901
LH908
NH2177

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
BC552:  OKA -> NGO
AC849:  LHR -> YYZ
JL106:  ITM -> HND
PQ448:  TBS -> ODS
JL901:  HND -> OKA
LH908:  FRA -> LHR
NH2177: NRT -> ITM

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
NRT -> ITM -> HND -> OKA -> NGO
LHR -> YYZ
TBS -> ODS
FRA -> LHR

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** NIHON LY TO FL

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** FLY TO NIHON

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/birds/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/birds/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
