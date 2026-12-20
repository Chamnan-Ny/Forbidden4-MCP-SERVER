# Play Nice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B86E1DF1584914B`
> Repository: HHousen/PicoCTF-2021
> Original path: Cryptography/Play Nice/README.md
> Source: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Play%20Nice/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF 2021
**Difficulty:** 

## Description

Not all ancient ciphers were so bad... The flag is not in standard format. nc mercury.picoctf.net 6057 playfair.py Program

## Concept

Not all ancient ciphers were so bad... The flag is not in standard format. nc mercury.picoctf.net 6057 playfair.py Program

## Objective

Reproduce the documented solution for Play Nice and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

netcat, python, dcode

## Phases

### exploitation: Solution

1. Look at the source code and at the bottom it links to the Wikipedia page for a Playfair cipher 2. Find a Playfair cipher decoder, such as DCode. Paste in the ciphertext y7bcvefqecwfste224508y1ufb21ld and the alphabet/key meiktp6yh4wxruavj9no13fb8d027c5glzsq. Make sure to increase the grid size to 6x6 so the entire alphabet fits. 3. Click "Decrypt" to get WD9BUKBSPDTJ7SKD3KL8D6OA3F03G0 convert this to lowercase with python -c "print('WD9BUKBSPDTJ7SKD3KL8D6OA3F03G0'.lower())" to get wd9bukbspdt

## Source

- Repository: `HHousen/PicoCTF-2021`
- Path: `Cryptography/Play Nice/README.md`
- Commit: `86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc`
- URL: https://github.com/HHousen/PicoCTF-2021/blob/86cc8ef2e07c5e09e8f7ceb4afbd4081a4ae52dc/Cryptography/Play%20Nice/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
