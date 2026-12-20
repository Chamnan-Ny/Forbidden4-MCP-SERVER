# ShiftingAway

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F8BDB148BA0E24B5`
> Repository: silly-lily/CTF-Writeups
> Original path: 2026_BroncoCTF/Crypto/ShiftingAway/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_BroncoCTF/Crypto/ShiftingAway/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2026 BroncoCTF
**Difficulty:** 

## Description

I'm slowly shifting, shifting afar Char after char, char after char I'm slowly shifting (shifting afar) And it feels like I'm fighting Underscores against the stream Braces against the stream (Source Material: Mr. Probz, 2013) <REDACTED_FLAG>

## Concept

I'm slowly shifting, shifting afar Char after char, char after char I'm slowly shifting (shifting afar) And it feels like I'm fighting Underscores against the stream Braces against the stream (Source Material: Mr. Probz, 2013) <REDACTED_FLAG>

## Objective

Reproduce the documented solution for ShiftingAway and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag

## Tools

python

## Phases

### flag_recovery: Flag

<REDACTED_FLAG> The flag can be recovered by shifting each letter by its index. If the shifted index is greater than 26, it wraps around. If a letter is lowercase, the shifted letter is lowercase. Additionally if the letter is uppercase, the shifted letter is also uppercase. If a character isn't a letter than it's kep the same:

```python
# soln.py
ct = '<REDACTED_FLAG>'

offset = 0

pt = ''

for i in range(0,len(ct)):

    if ct[i].isalpha():

        shifted = chr((ord(ct[i].upper()) - ord('A') + offset) % 26 + ord('A'))
        shifted = shifted.lower() if ct[i].islower() else shifted
       
        pt+=shifted
        offset+=1

    else:
        pt+=ct[i]
        offset+=1

print(pt)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2026_BroncoCTF/Crypto/ShiftingAway/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_BroncoCTF/Crypto/ShiftingAway/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
