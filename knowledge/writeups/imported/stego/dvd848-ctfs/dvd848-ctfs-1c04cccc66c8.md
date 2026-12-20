# Ducking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E0E65B0465B11503`
> Repository: Dvd848/CTFs
> Original path: 2021_Technion_DDD/Ducking.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion_DDD/Ducking.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `image_steganography`
**Platform:** 2021 Technion DDD
**Difficulty:** 

## Description

I hid a flag in my favorite photo, try to find it! 🦆🦆🦆 An image was attached.

## Concept

I hid a flag in my favorite photo, try to find it! 🦆🦆🦆 An image was attached.

## Objective

Reproduce the documented solution for Ducking and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

strings, steghide

## Phases

### exploitation: Solution

We start by searching for strings within the attached image: Notice "passphrase:duck" - that's a clear hint for using steghide:

```bash
┌──(user@kali)-[/media/sf_CTFs/ducky_debug_duck/Ducking]
└─$ strings ducking.jpg -n 10
passphrase:duck
'9=82<.342
!22222222222222222222222222222222222222222222222222
%&'()*456789:CDEFGHIJSTUVWXYZcdefghijstuvwxyz
&'()*56789:CDEFGHIJSTUVWXYZcdefghijstuvwxyz
xVW-lDQXas
dU*1Uv.ThCt
```

### exploitation: Solution (command 2)

We start by searching for strings within the attached image: Notice "passphrase:duck" - that's a clear hint for using steghide:

```bash
┌──(user@kali)-[/media/sf_CTFs/ducky_debug_duck/Ducking]
└─$ steghide extract -sf ducking.jpg -p duck
wrote extracted data to "flag.txt".

┌──(user@kali)-[/media/sf_CTFs/ducky_debug_duck/Ducking]
└─$ cat flag.txt
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_Technion_DDD/Ducking.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_Technion_DDD/Ducking.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
