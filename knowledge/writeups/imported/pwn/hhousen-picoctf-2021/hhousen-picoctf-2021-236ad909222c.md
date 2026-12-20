# Stonks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8726FB43B5755C83`
> Repository: HHousen/PicoCTF-2021
> Original path: Binary Exploitation/Stonks/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Binary%20Exploitation/Stonks/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: binary_exploitation

**Category:** `binary_exploitation`
**Subcategory:** `format_string`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

I decided to try something noone else has before. I made a bot to automatically trade stonks for me using AI and machine learning. I wouldn't believe you if you told me it's unsecure! vuln.c nc mercury.picoctf.net 16439 Program Source

## Concept

I decided to try something noone else has before. I made a bot to automatically trade stonks for me using AI and machine learning. I wouldn't believe you if you told me it's unsecure! vuln.c nc mercury.picoctf.net 16439 Program Source

## Objective

Reproduce the documented solution for Stonks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, pwntools, john

## Phases

### exploitation: Solution

1. We can compile the c source code using gcc -g -m32 vuln.c -o vuln and then we can generate a pwntools template using pwn template --host mercury.picoctf.net --port 16439 vuln. 2. This is a standard format string vulnerability. It even tells us that the program is vulnerable to a format string attack when we compile it. 3. Resources to learn about format string attacks: Syracuse University Lecture Notes / OWASP / LiveOverflow on YouTube / John Hammond PicoCTF 2017 'I've Got a Secret' on YouTub

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Binary Exploitation/Stonks/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Binary%20Exploitation/Stonks/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
