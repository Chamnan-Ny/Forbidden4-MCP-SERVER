# crackme-py

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-641CA13A3CD12A4F`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/crackme-py.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/crackme-py.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** picoCTF
**Difficulty:** 

## Description

As we can see from reading the code, this is ROT47 encryption. The flag: <REDACTED_FLAG>.

## Concept

As we can see from reading the code, this is ROT47 encryption. The flag: <REDACTED_FLAG>.

## Objective

Reproduce the documented solution for crackme-py and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python, file, cyberchef

## Phases

### exploitation: Solution

As we can see from reading the code, this is ROT47 encryption. The flag: <REDACTED_FLAG>.

```javascript
┌──(user@kali)-[/media/sf_CTFs/pico/crackme-py]
└─$ node
> const chef = require("/home/user/utils/CyberChef/");
undefined
> chef.ROT47("A:4@r%uL`M-^M0c0AbcM-MFE0cdhb52g2N")
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/crackme-py.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/crackme-py.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
