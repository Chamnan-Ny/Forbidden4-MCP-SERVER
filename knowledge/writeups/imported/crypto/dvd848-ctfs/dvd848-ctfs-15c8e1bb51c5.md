# Basis32

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-08F31A9548D29C52`
> Repository: Dvd848/CTFs
> Original path: 2020_BSidesTLV/Basis32.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_BSidesTLV/Basis32.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2020 BSidesTLV
**Difficulty:** 

## Description

We captured this message from Shabak's traffic, Can you decode the message? Message: טייצעשדומםךהרץסעזאשדא6תמם53ץ6עך7ךץקזטשכעמםתזג3ףהכ5הז65ת7טינקזשיףזיןפג3דחם5שזע5דטםץןץמ33עםםשקת===

## Concept

We captured this message from Shabak's traffic, Can you decode the message? Message: טייצעשדומםךהרץסעזאשדא6תמם53ץ6עך7ךץקזטשכעמםתזג3ףהכ5הז65ת7טינקזשיףזיןפג3דחם5שזע5דטםץןץמ33עםםשקת===

## Objective

Reproduce the documented solution for Basis32 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, strings

## Phases

### exploitation: Solution

This indeed looks like base32, just with Hebrew characters instead of English ones. English is written left-to-right while Hebrew is written right-to-left, so for starters, let's take a look at this text left-to-right: Now, we know that the flag format is either BSidesTLV{} or BSidesTLV2020{}, so let's align the common prefix with our string and see what we get: Output: This looks good, since the second and third character of both strings are equal. So, this might be a simple substitution proces

```python
s = "טייצעשדומםךהרץסעזאשדא6תמם53ץ6עך7ךץקזטשכעמםתזג3ףהכ5הז65ת7טינקזשיףזיןפג3דחם5שזע5דטםץןץמ33עםםשקת==="
print(s)
print(base64.b32encode(b"BSidesTLV").decode("ascii"))
```

**Expected:** Output: This looks good, since the second and third character of both strings are equal.

### exploitation: Solution (command 2)

This indeed looks like base32, just with Hebrew characters instead of English ones. English is written left-to-right while Hebrew is written right-to-left, so for starters, let's take a look at this text left-to-right: Now, we know that the flag format is either BSidesTLV{} or BSidesTLV2020{}, so let's align the common prefix with our string and see what we get: Output: This looks good, since the second and third character of both strings are equal. So, this might be a simple substitution proces

Documented artifact:
'2': '',
'3': '',
'4': '',
'5': '',
'6': '',
'7': '',
'A': '',
'B': '',
'C': '',
'D': 'ד',
'E': 'ה',
'F': 'ו',
'G': '',
'H': '',
'I': 'ט',
'J': 'י',
'K': 'ך',
'L': '',
'M': '',
'N': 'ם',
'O': 'מ',
'P': '',
'Q': '',
'R': '',
'S': 'ע',
'T': '',
'U': '',
'V': 'ץ',
'W': 'צ',
'X': '',
'Y': 'ר',
'Z': 'ש',

**Expected:** Output: This looks good, since the second and third character of both strings are equal.

### exploitation: Solution (command 3)

This indeed looks like base32, just with Hebrew characters instead of English ones. English is written left-to-right while Hebrew is written right-to-left, so for starters, let's take a look at this text left-to-right: Now, we know that the flag format is either BSidesTLV{} or BSidesTLV2020{}, so let's align the common prefix with our string and see what we get: Output: This looks good, since the second and third character of both strings are equal. So, this might be a simple substitution proces

```python
import base64

s = "טייצעשדומםךהרץסעזאשדא6תמם53ץ6עך7ךץקזטשכעמםתזג3ףהכ5הז65ת7טינקזשיףזיןפג3דחם5שזע5דטםץןץמ33עםםשקת==="

def char_range(start, end):
    return [chr(x) for x in range(ord(start), ord(end) + 1)]

hebrew  = "".join(char_range('2', '7') + char_range('א', 'ש'))
english = "".join(char_range('2', '7') + char_range('A', 'Z'))

translated = s.translate(str.maketrans(hebrew, english))
print(translated)
```

**Expected:** Output: This looks good, since the second and third character of both strings are equal.

## Source

- Repository: `Dvd848/CTFs`
- Path: `2020_BSidesTLV/Basis32.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2020_BSidesTLV/Basis32.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
