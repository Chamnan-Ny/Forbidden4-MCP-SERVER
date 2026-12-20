# Take it easy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E1EDABD927EB9590`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/csaw-quals-2020/take-it-easy/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/csaw-quals-2020/take-it-easy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

They give you a wireshark binary, and it's like 8MB. That's huge and reversing will be terrible. Diff it because the challenge author probably just tacked on the challenge bit onto the existing binary But what to diff against??? Lmao, its probably just the one they had on their harddrive... bet you it's just the generic binary from Ubuntu 18.04 apt repo Guess what, turns out the wireshark we had on my server from Ubuntu 18.04 apt repo is the exact same file size and version... but some bytes are changed Comparing the bytes, they're all in instructions, and don't result in semantic difference. Yeah so it just so happened, that like few weeks ago sampriti linked this blog in our groupchat abou

## Concept

They give you a wireshark binary, and it's like 8MB. That's huge and reversing will be terrible. Diff it because the challenge author probably just tacked on the challenge bit onto the existing binary But what to diff against??? Lmao, its probably just the one they had on their harddrive... bet you it's just the generic binary from Ubuntu 18.04 apt repo Guess what, turns out the wireshark we had on my server from Ubuntu 18.04 apt repo is the exact same file size and version... but some bytes are changed Comparing the bytes, they're all in instructions, and don't result in semantic difference. Yeah so it just so happened, that like few weeks ago sampriti linked this blog in our groupchat abou

## Objective

Reproduce the documented solution for Take it easy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 2.

## Tools

file, steghide, wireshark

## Phases

### analysis: Step 2.

Oh no, our fuck.out is not looking like a legit data!!! What ever will we do?? Well the first part of the fuck.out looks like: Hmmmm XOR! ??? Very interesting, do you want me to XOR it ??? In fact yes, use your guess god powers, fuck.out is actually a JPEG but xored with the key XOR!. (See xorit.py)

Documented artifact:
Offset(h) 00 01 02 03 04 05 06 07 08 09 0A 0B 0C 0D 0E 0F

00000000  58 4F 52 21 A7 97 AD C1 58 5F 18 67 11 09 52 20  XOR!§—.ÁX_.g..R 
00000010  59 4F 52 20 58 4E 52 21 A7 94 52 62 58 6F 44 39  YOR XNR!§”RbXoD9
00000020  44 57 46 01 44 55 4E 05 7A 6F 74 11 08 7B 62 0D  DWF.DUN.zot..{b.

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/csaw-quals-2020/take-it-easy/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/csaw-quals-2020/take-it-easy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
