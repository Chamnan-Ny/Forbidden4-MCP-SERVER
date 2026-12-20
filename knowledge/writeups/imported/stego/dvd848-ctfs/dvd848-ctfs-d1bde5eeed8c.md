# On1nsH3vE1aYr3s

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1D0E9EDA453F8D0B`
> Repository: Dvd848/CTFs
> Original path: 2024_BSidesTLV/On1nsH3vE1aYr3s.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_BSidesTLV/On1nsH3vE1aYr3s.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `general`
**Platform:** 2024 BSidesTLV
**Difficulty:** 

## Description

I Know the flag was there, I remember it was made out of 3 pieces... What i forgot is how to extract it, maybe i made it easy for myself and it wont take me a year to solve it..... Can you find the pieces and assemble the flag ? when you find the flag dont forget to submit it in the correct format

## Concept

I Know the flag was there, I remember it was made out of 3 pieces... What i forgot is how to extract it, maybe i made it easy for myself and it wont take me a year to solve it..... Can you find the pieces and assemble the flag ? when you find the flag dont forget to submit it in the correct format

## Objective

Reproduce the documented solution for On1nsH3vE1aYr3s and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

curl, wget, file

## Phases

### exploitation: Solution

In the attached website we find a list of multiple image files to download, e.g.: Let's download all the files: Each image contained a short text, e.g. "{I will have overtime pay on this paycheck}". We'll use an OCR to find the ones that contain the flag format: OCR didn't manage to correctly extract the full file contents, but here it is: Combine the three and we get <REDACTED_FLAG>.

```bash
┌──(user@kali)-[/media/sf_CTFs/bsides/On1nsH3vE1aYr3s]
└─$ curl https://bstlv24-on1nsh3ve1ayr3s.chals.io/ -s | tail
 image_yyDAyx4YlHmgc3jYGkFa4y8.png
 image_z0n6YwRN75nlwEPYsJRLZzq.png
 image_z2qZ3YTPBbBsEQv5ce7wdxT.png
 image_z9CA5heiTCp12yw7ymzYnSA.png
 image_zNpHouxFeyWLbNGYVXrHXiZ.png
 image_zQN9CqhnAe85if9bLAhgXdO.png
 image_zdk92CAzWUtG2S4ziBV02yQ.png
 image_zp2g5rcvHQSxJBoAjBnawKf.png
```

### exploitation: Solution (command 2)

In the attached website we find a list of multiple image files to download, e.g.: Let's download all the files: Each image contained a short text, e.g. "{I will have overtime pay on this paycheck}". We'll use an OCR to find the ones that contain the flag format: OCR didn't manage to correctly extract the full file contents, but here it is: Combine the three and we get <REDACTED_FLAG>.

```bash
URL="https://bstlv24-on1nsh3ve1ayr3s.chals.io/" && wget -q -O - "$URL" | grep -oP '(?<=href=")[^"]*' | while read -r link; do wget "$URL/$link"; done
```

### exploitation: Solution (command 3)

In the attached website we find a list of multiple image files to download, e.g.: Let's download all the files: Each image contained a short text, e.g. "{I will have overtime pay on this paycheck}". We'll use an OCR to find the ones that contain the flag format: OCR didn't manage to correctly extract the full file contents, but here it is: Combine the three and we get <REDACTED_FLAG>.

```bash
┌──(user@kali)-[/media/sf_CTFs/bsides/On1nsH3vE1aYr3s/tmp]
└─$ find . -name "*.png" | xargs -I {} sh -c 'if tesseract "{}" stdout | grep -q "^BSidesTLV"; then echo {}; fi' 2>/dev/null
./image_pYNVWis8fR73UaVDD9v2024.png
./image_UeP0IjxMNfl5k6CxmJ02024.png
./image_58dki2vB3jxNmUXemaW2024.png
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2024_BSidesTLV/On1nsH3vE1aYr3s.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2024_BSidesTLV/On1nsH3vE1aYr3s.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
