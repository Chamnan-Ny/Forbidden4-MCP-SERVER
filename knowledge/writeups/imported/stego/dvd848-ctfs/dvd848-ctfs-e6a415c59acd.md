# Static Scripting 4

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EDD8FAD0468AD63`
> Repository: Dvd848/CTFs
> Original path: 2021_Technion/Static_Scripting_4.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion/Static_Scripting_4.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 2021 Technion
**Difficulty:** 

## Description

We know you all waited for it...and now it's back! The new installment in our (in)famous series, Static Scripting 4 - Saved by the BEL.

## Concept

We know you all waited for it...and now it's back! The new installment in our (in)famous series, Static Scripting 4 - Saved by the BEL.

## Objective

Reproduce the documented solution for Static Scripting 4 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

netcat, python, file

## Phases

### exploitation: Solution

Opening a netcat connection to the attached server, we hear several "rings" before the connection gets closed. This must be the infamous BEL character! We can capture the output via standard shell redirection: Then inspect it with a hex editor, e.g.: We can double check that there are only two unique characters in the file: Usually, when we get a file with two unique values, there are two things to try: 1. Interpret as binary 2. Interpret as pixels in an image Since the former did yield anything

```bash
┌──(user@kali)-[/media/sf_CTFs/technion/Static_Scripting_4]
└─$ nc ctf.cs.technion.ac.il 4221 > output.txt
```

**Expected:** output via standard shell redirection: Then inspect it with a hex editor, e.

### exploitation: Solution (command 2)

Opening a netcat connection to the attached server, we hear several "rings" before the connection gets closed. This must be the infamous BEL character! We can capture the output via standard shell redirection: Then inspect it with a hex editor, e.g.: We can double check that there are only two unique characters in the file: Usually, when we get a file with two unique values, there are two things to try: 1. Interpret as binary 2. Interpret as pixels in an image Since the former did yield anything

```bash
┌──(user@kali)-[/media/sf_CTFs/technion/Static_Scripting_4]
└─$ xxd -g 1 --skip 38096 --length 96 output.txt
000094d0: 00 07 07 00 00 07 07 07 00 07 07 07 00 00 07 07  ................
000094e0: 00 00 00 07 07 00 00 07 07 07 00 00 00 07 07 07  ................
000094f0: 00 00 07 00 00 00 07 07 00 00 07 07 07 00 00 00  ................
00009500: 07 00 00 00 07 07 00 00 07 00 00 00 07 00 00 07  ................
00009510: 07 00 00 07 07 00 07 00 00 00 07 00 00 00 00 00  ................
00009520: 07 07 07 00 07 00 07 07 07 07 07 07 00 00 00 00  ................
```

**Expected:** output via standard shell redirection: Then inspect it with a hex editor, e.

### exploitation: Solution (command 3)

Opening a netcat connection to the attached server, we hear several "rings" before the connection gets closed. This must be the infamous BEL character! We can capture the output via standard shell redirection: Then inspect it with a hex editor, e.g.: We can double check that there are only two unique characters in the file: Usually, when we get a file with two unique values, there are two things to try: 1. Interpret as binary 2. Interpret as pixels in an image Since the former did yield anything

```bash
┌──(user@kali)-[/media/sf_CTFs/technion/Static_Scripting_4]
└─$ hexdump -v -e '/1 "%02x\n"' output.txt | sort | uniq
00
07
```

**Expected:** output via standard shell redirection: Then inspect it with a hex editor, e.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Technion/Static_Scripting_4.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion/Static_Scripting_4.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
