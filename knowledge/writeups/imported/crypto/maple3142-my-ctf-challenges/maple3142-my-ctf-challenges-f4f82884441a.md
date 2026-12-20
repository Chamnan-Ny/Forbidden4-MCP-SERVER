# SC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-121FC17751085F02`
> Repository: maple3142/My-CTF-Challenges
> Original path: AIS3 Pre-exam 2022/SC/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/SC/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** AIS 3 Pre Exam 2022
**Difficulty:** 

## Description

一個很簡單的 Substitution cipher，使用了同個替換同時加密了 cipher.py 和 flag.txt。

## Concept

一個很簡單的 Substitution cipher，使用了同個替換同時加密了 cipher.py 和 flag.txt。

## Objective

Reproduce the documented solution for SC and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

利用 cipher.py 和 cipher.py.enc 可以找出那個替換，將它反過來就能解密 flag.txt。

```python
Ti = str.maketrans(open('cipher.py.enc').read(), open('cipher.py').read())
print(open('flag.txt.enc').read().translate(Ti).strip())
```

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AIS3 Pre-exam 2022/SC/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AIS3%20Pre-exam%202022/SC/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
