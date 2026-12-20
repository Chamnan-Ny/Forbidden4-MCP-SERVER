# rev/bilingual

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EE03C17633CC352`
> Repository: TheRoundRoads/DownUnderCTF2025
> Original path: rev/bilingual/solution.md
> Source: https://github.com/TheRoundRoads/DownUnderCTF2025/blob/09e11e28e90a2a8eea78863e5e995dd7c60c9409/rev/bilingual/solution.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** DownUnderCTF 2025
**Difficulty:** 

## Description

The python portion checks that the length of the password is 12. The DLL portion checks that password[0] == "H". It also sets a global variable DAT_180009000 = 0x7a, which will be used later on in Check4.

## Concept

The python portion checks that the length of the password is 12. The DLL portion checks that password[0] == "H". It also sets a global variable DAT_180009000 = 0x7a, which will be used later on in Check4.

## Objective

Reproduce the documented solution for rev/bilingual and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Check2
- Check3

## Tools

python, strings, file, ghidra

## Phases

### analysis: Check2

The python portion passes this function as a parameter to the DLL Check2 function: We can easily reverse it to find that it checks for: password[5] == "p" and password[6] == "h" It also sets DAT_180009001 = 0x6d, which is used later on in Check4.

```python
def callback(i):return ord(password[i-3])+3
```

### analysis: Check3

For both Check3 and Check4, python's eval function is being passed as the parameter to the DLL function. We can see that in Check3, the DLL stores some wide strings in memory, including ord(%s[%d]). It is likely that these will be passed into the python's eval function. To make things easier to myself, I added a line within the callback function, to print whatever string is being passed into it. This can be found in bilingual_patched.py: This made it much easier to reverse, and we can actually s

```python
def eval_int(v): print(v); return int(eval(v))
```

**Expected:** output gotten is, the code attempts to call ord(PASSWORD[i]) for all i = 0.

## Source

- Repository: `TheRoundRoads/DownUnderCTF2025`
- Path: `rev/bilingual/solution.md`
- Commit: `09e11e28e90a2a8eea78863e5e995dd7c60c9409`
- URL: https://github.com/TheRoundRoads/DownUnderCTF2025/blob/09e11e28e90a2a8eea78863e5e995dd7c60c9409/rev/bilingual/solution.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
