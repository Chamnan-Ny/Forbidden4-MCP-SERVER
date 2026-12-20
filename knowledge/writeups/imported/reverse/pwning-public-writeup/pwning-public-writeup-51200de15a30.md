# dec dec dec

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4E6E6263CF89A01E`
> Repository: pwning/public-writeup
> Original path: twctf2018/dec_dec_dec/readme.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/dec_dec_dec/readme.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Twctf 2018
**Difficulty:** 

## Description

A simple binary that encodes your input and compares it to a fixed string.

## Concept

A simple binary that encodes your input and compares it to a fixed string.

## Objective

Reproduce the documented solution for dec dec dec and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

The binary passes your input through three encoding stages: The first stage is base64, easily recognized by the embedded string table ("ABCDEF...XYZabcdef...XYZ0123456789+/"). The next stage is rot13, which can be deduced from the fact that it checks for alphabetic characters and adds a constant mod 26 to them. The final stage is uuencoding, an older encoding technique. This is like base64, but uses a different alphabet (ASCII characters 32-96) and prepends a length byte to the input. A simple P

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2018/dec_dec_dec/readme.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2018/dec_dec_dec/readme.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
