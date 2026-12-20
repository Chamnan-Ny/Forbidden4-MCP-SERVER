# endianness-v2 picoCTF 2024 Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-765597DE233BA198`
> Repository: url/picoctfsolutions-com-ccc7c597d3
> Original path: https://picoctfsolutions.com/picoctf-2024-endianness-v2
> Source: https://picoctfsolutions.com/picoctf-2024-endianness-v2
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

Here's a file that was recovered from a 32-bits system that organized the bytes a weird way. We're not even sure what type of file it is. Download it here and see what you can get out of it Setup CyberChef workflow Download the provided file (hurt.c). Get the files from the challenge page on CyLab Security Academy (formerly play.picoctf.org). Open CyberChef (or use a local script) to perform the endianness swap.

## Concept

Here's a file that was recovered from a 32-bits system that organized the bytes a weird way. We're not even sure what type of file it is. Download it here and see what you can get out of it Setup CyberChef workflow Download the provided file (hurt.c). Get the files from the challenge page on CyLab Security Academy (formerly play.picoctf.org). Open CyberChef (or use a local script) to perform the endianness swap.

## Objective

Reproduce the documented solution for endianness-v2 picoCTF 2024 Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

strings, file, binwalk, foremost, volatility, cyberchef, git

## Phases

### exploitation: Solution

Want to try it yourself first? The guided walkthrough reveals hints one step at a time. This builds on the basic endianness challenge by applying byte-order swapping to forensics. Instead of simple word conversion, you fix a corrupted image file by swapping 32-bit chunks. 1. Step 1Convert to hexObservationThe file has a .c extension, but the description says its bytes were reorganized. That is binary data wearing the wrong name, so look at the raw hex before transforming anything.Load the file i

**Expected:** reveals hints one step at a time.

## Source

- Repository: `url/picoctfsolutions-com-ccc7c597d3`
- Path: `https://picoctfsolutions.com/picoctf-2024-endianness-v2`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2024-endianness-v2

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
