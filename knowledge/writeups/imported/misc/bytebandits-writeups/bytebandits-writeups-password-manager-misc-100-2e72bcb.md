# Password Manager (misc-100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6B0546D53388E1C9`
> Repository: ByteBandits/writeups
> Original path: ekoparty-pre-ctf-2015/misc/password-manager/chaitan94/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/ekoparty-pre-ctf-2015/misc/password-manager/chaitan94/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Ekoparty Pre CTF 2015
**Difficulty:** 

## Description

Public ekoparty pre ctf 2015 write-up for Password Manager (misc-100).

## Concept

Reproduce the documented solution for Password Manager (misc-100) and recover the flag.

## Objective

Reproduce the documented solution for Password Manager (misc-100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
pwsafe2john mypasswords > hash.txt
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
ALNUM = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
c = 0
q = ''

def rec(i, s):
    if i > 4: return
    global c, q
    c += 1
    q += ''.join(s + ['\n'])
    if c % 100000 == 0:
        with open("wordlist", "a") as f:
            f.write(q)
        q = ''
    for a in ALNUM:
        rec(i + 1, s + [a])

rec(0, [])
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
john -w=wordlist hash.txt
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `ekoparty-pre-ctf-2015/misc/password-manager/chaitan94/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/ekoparty-pre-ctf-2015/misc/password-manager/chaitan94/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
