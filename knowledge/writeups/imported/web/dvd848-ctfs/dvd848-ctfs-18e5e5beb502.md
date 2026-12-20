# Bashmach Alpha Hanukkah Riddle - חידת בסמ"ח אלפא לחנוכה

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A8AB1213019C391`
> Repository: Dvd848/CTFs
> Original path: 2022_BasmachAlpha/README.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_BasmachAlpha/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** 2022 BasmachAlpha
**Difficulty:** 

## Description

Basmach Alpha released a short riddle for Hanukkah in their Instagram channel.

## Concept

Basmach Alpha released a short riddle for Hanukkah in their Instagram channel.

## Objective

Reproduce the documented solution for Bashmach Alpha Hanukkah Riddle - חידת בסמ"ח אלפא לחנוכה and recover the flag.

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

The address bar in the image says: MJZW2Y3IFVQWY4DIMEWW22LSMFRWYZJOO5SWELTBOBYC6===. The image also contains many XXXII strings, which in Roman Numerals means 32. So let's decode the text as base32: We visit the website and see a Hanukia with 8 candles, some lit and some not. This immediately looks like binary, where if a candle it lit we translate it to 1 and otherwise 0. Each Hanukia is a byte! We can click the arrow button to get additional Hanukias with different candles. However, the last H

```bash
┌──(user@kali)-[/media/sf_CTFs/basmach]
└─$ echo MJZW2Y3IFVQWY4DIMEWW22LSMFRWYZJOO5SWELTBOBYC6=== | base32 -d
bsmch-alpha-miracle.web.app/
```

**Expected:** The universe is big. It’s vast and complicated and ridiculous. And sometimes, very rarely, impossible things just happen and we call them miracles
...
┌──(user@kali)-[/media/sf_CTFs/basmach]
└─$ python3 solve.py
<REDACTED_VALUE>

### exploitation: Solution (command 2)

The address bar in the image says: MJZW2Y3IFVQWY4DIMEWW22LSMFRWYZJOO5SWELTBOBYC6===. The image also contains many XXXII strings, which in Roman Numerals means 32. So let's decode the text as base32: We visit the website and see a Hanukia with 8 candles, some lit and some not. This immediately looks like binary, where if a candle it lit we translate it to 1 and otherwise 0. Each Hanukia is a byte! We can click the arrow button to get additional Hanukias with different candles. However, the last H

Documented artifact:
00011011
10011110
01001010
11000111
11101111
00001101
00101001
10111101
10100101
10111

**Expected:** The universe is big. It’s vast and complicated and ridiculous. And sometimes, very rarely, impossible things just happen and we call them miracles
...
┌──(user@kali)-[/media/sf_CTFs/basmach]
└─$ python3 solve.py
<REDACTED_VALUE>

### exploitation: Solution (command 3)

The address bar in the image says: MJZW2Y3IFVQWY4DIMEWW22LSMFRWYZJOO5SWELTBOBYC6===. The image also contains many XXXII strings, which in Roman Numerals means 32. So let's decode the text as base32: We visit the website and see a Hanukia with 8 candles, some lit and some not. This immediately looks like binary, where if a candle it lit we translate it to 1 and otherwise 0. Each Hanukia is a byte! We can click the arrow button to get additional Hanukias with different candles. However, the last H

```python
huffman_dict = {
    '000': 'E',    '101': ' ',     '0011': 'N',
    '0100': 'L',   '0111': 'T',    '1001': 'A',
    '1110': 'I',   '1111': 'S',    '00100': 'V',
    '01010': 'U',  '01101': 'H',   '01011': 'O',
    '10000': 'P',  '11000': 'C',   '11001': 'R',
    '11010': 'D',  '11011': 'M',   '001010': '.',
    '001011': ',', '011000': 'B',  '011001': 'G',
    '100010': 'Y', '1000110': 'W', '10001110': '\'',
    '10001111': 'J'
}

def huffman_decode(dictionary, text):
    res = ""
    while text:
        for k in dictionary:
            if text.startswith(k):
                res += dictionary[k]
                text = text[len(k):]
    return res

print(huffman_decode(huffman_dict, '00011011100111100100101011000111111011110000110100101001101111011010010110111'))
```

**Expected:** The universe is big. It’s vast and complicated and ridiculous. And sometimes, very rarely, impossible things just happen and we call them miracles
...
┌──(user@kali)-[/media/sf_CTFs/basmach]
└─$ python3 solve.py
<REDACTED_VALUE>

## Source

- Repository: `Dvd848/CTFs`
- Path: `2022_BasmachAlpha/README.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2022_BasmachAlpha/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
