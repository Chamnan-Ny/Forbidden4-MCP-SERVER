# Overload

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD0E0FA44358FF35`
> Repository: HeroCTF/HeroCTF_v4
> Original path: Prog/Overload/README.md
> Source: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Prog/Overload/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** HeroCTF V 4
**Difficulty:** 

## Description

Find the flag hidden in this txt file. Format : <REDACTED_FLAG> Author : xanhacks

## Concept

Find the flag hidden in this txt file. Format : <REDACTED_FLAG> Author : xanhacks

## Objective

Reproduce the documented solution for Overload and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write up
- Write up (command 2)
- Write up (command 3)

## Tools

python, file

## Phases

### analysis: Write up

To solve this challenge you need to remove all the uppercase characters from the overload.txt file. 1. Using a python script to print only not uppercase character : 2. Using bash :

```python
#!/usr/bin/env python3

with open("overload.txt", "r") as overload:
    content = overload.readline().strip()

    for c in content:
        if not c.isupper():
            print(c, end="")
```

### analysis: Write up (command 2)

To solve this challenge you need to remove all the uppercase characters from the overload.txt file. 1. Using a python script to print only not uppercase character : 2. Using bash :

```bash
python3 solve.py
<REDACTED_FLAG>
```

### analysis: Write up (command 3)

To solve this challenge you need to remove all the uppercase characters from the overload.txt file. 1. Using a python script to print only not uppercase character : 2. Using bash :

```bash
tr -d '[:upper:]' < overload.txt
<REDACTED_FLAG>
```

## Source

- Repository: `HeroCTF/HeroCTF_v4`
- Path: `Prog/Overload/README.md`
- Commit: `33057ed37e9c119c4ac9f949c9c14c451e46af4c`
- URL: https://github.com/HeroCTF/HeroCTF_v4/blob/33057ed37e9c119c4ac9f949c9c14c451e46af4c/Prog/Overload/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
