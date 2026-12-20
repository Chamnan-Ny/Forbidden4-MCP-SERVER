# Poly321

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EC385C9C4EED6434`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Crypto/Poly321/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Crypto/Poly321/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

An unskilled mathematician has created an encryption function. Can you decrypt the message ? Format : <REDACTED_FLAG> Author : xanhacks

## Concept

An unskilled mathematician has created an encryption function. Can you decrypt the message ? Format : <REDACTED_FLAG> Author : xanhacks

## Objective

Reproduce the documented solution for Poly321 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)

## Tools

python, file

## Phases

### analysis: Write up

To decrypt, you can use the bruteforce way as the entry set is small (only chars and symbols). Execution :

```python
from string import printable

cipher = [378504, 1040603, 1494654, 1380063, 1876119, 1574468, 1135784, 1168755, 1534215, 866495, 1168755, 1534215, 866495, 1657074, 1040603, 1494654, 1786323, 866495, 1699439, 1040603, 922179, 1236599, 866495, 1040603, 1343210, 980199, 1494654, 1786323, 1417584, 1574468, 1168755, 1380063, 1343210, 866495, 188499, 127550, 178808, 135303, 151739, 127550, 112944, 178808, 1968875]

for c in cipher:
    for p in printable:
        v = ord(p)

        if v + pow(v, 2) + pow(v, 3) == c:
            print(p, end="")
            break
```

### analysis: Write up (command 2)

To decrypt, you can use the bruteforce way as the entry set is small (only chars and symbols). Execution :

```bash
python3 decrypt.py
<REDACTED_FLAG>
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Crypto/Poly321/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Crypto/Poly321/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
