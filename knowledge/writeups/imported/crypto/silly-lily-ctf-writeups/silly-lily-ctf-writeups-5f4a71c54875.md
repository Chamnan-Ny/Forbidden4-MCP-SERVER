# Fortune Teller

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-53485362A1DF7B84`
> Repository: silly-lily/CTF-Writeups
> Original path: 2026_UTCTF/Cryptography/Fortune_Teller/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_UTCTF/Cryptography/Fortune_Teller/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2026 UTCTF
**Difficulty:** 

## Description

Our security team built a "cryptographically secure" random number generator. The lead engineer assured us it was basically AES. He has since been let go. By Garv (@GarvK07 on discord) Challenge Files: lcg.txt

## Concept

Our security team built a "cryptographically secure" random number generator. The lead engineer assured us it was basically AES. He has since been let go. By Garv (@GarvK07 on discord) Challenge Files: lcg.txt

## Objective

Reproduce the documented solution for Fortune Teller and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Flag

## Tools

python

## Phases

### flag_recovery: Flag

<REDACTED_FLAG>

```python
# soln.py
d_2 = (x_3-x_2)%m
d_1 = (x_2-x_1)%m

a = (d_2*pow(d_1,-1,m))%m
c = (x_2-a*x_1)%m

x_5 = (a*x_4+c)%m

ct = '3cff226828ec3f743bb820352aff1b7021b81b623cff31767ad428672ef6'
ct = bytes.fromhex(ct)

key = x_5.to_bytes(4, "big")
key = key*((len(ct) + 3) // 4)

pt = bytes([c ^ k for c, k in zip(ct, key)])
pt = pt.decode()

print(pt)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2026_UTCTF/Cryptography/Fortune_Teller/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_UTCTF/Cryptography/Fortune_Teller/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
