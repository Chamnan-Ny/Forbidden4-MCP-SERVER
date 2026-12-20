# Mask

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43D1B083A67747F9`
> Repository: pwning/public-writeup
> Original path: twctf2020/mask/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/mask/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Twctf 2020
**Difficulty:** 

## Description

{target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}

## Concept

{target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}/{target_ip} {target_ip}

## Objective

Reproduce the documented solution for Mask and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

These are IPv4 addresses with masks. Applying the mask to find the unique value within the mask (i.e., bitwise-and of address with the bitwise-inverse of the mask) gives us ASCII characters, which can be base64 decoded to obtain the flag.

```python
x = """
{target_ip}/{target_ip}
...
{target_ip}/{target_ip}
"""

def conv_num(x):
    a, b, c, d = [int(a) for a in x.split('.')]
    return ((a * 256 + b) * 256 + c) * 256 + d

x = [list(map(conv_num, x.split('/'))) for x in x.strip().split('\n')]
x = [a & ~b for a,b in x]
x = list(map(chr, x))
x = ''.join(x)
x = x.decode('base64')

print(repr(x))
```

**Expected:** gives us ASCII characters, which can be base64 decoded to obtain the flag.

## Source

- Repository: `pwning/public-writeup`
- Path: `twctf2020/mask/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/twctf2020/mask/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
