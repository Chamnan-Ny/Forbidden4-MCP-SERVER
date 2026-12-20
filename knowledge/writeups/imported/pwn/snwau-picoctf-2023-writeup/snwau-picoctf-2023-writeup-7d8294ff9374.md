# two-sum

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A528987DAF5080D3`
> Repository: snwau/picoCTF-2023-Writeup
> Original path: Binary Exploitation/two-sum/two-sum.md
> Source: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Binary%20Exploitation/two-sum/two-sum.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

100 points Category: Binary Exploitation Tags : #overflow #integermath

## Concept

100 points Category: Binary Exploitation Tags : #overflow #integermath

## Objective

Reproduce the documented solution for two-sum and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, file

## Phases

### exploitation: Solution

Plan of attack : 1. Select two numbers that overflow the maximum positive range of a signed integer when added, the first very close (or equal) to the maximum, the second just enough to overflow, such that the sum is less than the first number. Output from running the above input during the event (actual value of the flag has been redacted for the purposes of this write up) : $ echo -e "2147483647\n1" | nc saturn.picoctf.net 57395 n1 > n1 + n2 OR n2 > n1 + n2 What two positive numbers can make t

**Expected:** Output from running the above input during the event (actual value of the flag has been redacted for the purposes of this write up) : $ echo -e "2147483647\n1" | nc saturn.

## Source

- Repository: `snwau/picoCTF-2023-Writeup`
- Path: `Binary Exploitation/two-sum/two-sum.md`
- Commit: `a0564b2c6a2df9d4aee70d9b635f44655a367300`
- URL: https://github.com/snwau/picoCTF-2023-Writeup/blob/a0564b2c6a2df9d4aee70d9b635f44655a367300/Binary%20Exploitation/two-sum/two-sum.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
