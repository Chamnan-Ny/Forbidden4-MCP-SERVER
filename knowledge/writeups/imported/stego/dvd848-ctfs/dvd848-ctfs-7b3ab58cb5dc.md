# Finding Ducky - Part 3

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-199449180EF7E482`
> Repository: Dvd848/CTFs
> Original path: 2021_Technion/Finding_Ducky_-_Part_3.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion/Finding_Ducky_-_Part_3.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** 2021 Technion
**Difficulty:** 

## Description

A message from ducky! and he seems to be in trouble. Can you figure out what he meant with the new logo? A JPEG file was attached.

## Concept

A message from ducky! and he seems to be in trouble. Can you figure out what he meant with the new logo? A JPEG file was attached.

## Objective

Reproduce the documented solution for Finding Ducky - Part 3 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

file, steghide

## Phases

### exploitation: Solution

The previous challenge said: As you might have figured out by now, someone is following me, I might even be kidnapped by now. I don't know by who or why yet, but I think it has something to do with my research. I can't give you any information because I think they're watching my traffic, But I can tell you this, I hid something in the new logo with the passphrase duck_in_the_code. They're not smart enough to figure it out, but I know you are. Hope to see you soon. Given that we got a passphrase

```bash
┌──(user@kali)-[/media/sf_CTFs/technion/Finding_Ducky_-_Part_3]
└─$ cat cipher.txt
Look at my twitter, the flag is <REDACTED_FLAG>
84 366 446 496 402 66 111 340 280 243 131 157 429 263 181 273 143 407 470 356 125 176 333 467 343 161 188 115 306 179 419 466 253 156 278 316 72 317 485 348 320
```

**Expected:** ┌──(user@kali)-[/media/sf_CTFs/technion/Finding_Ducky_-_Part_3]
└─$ steghide extract -sf new_logo.jpeg -p duck_in_the_code
wrote extracted data to "cipher.txt".

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Technion/Finding_Ducky_-_Part_3.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion/Finding_Ducky_-_Part_3.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
