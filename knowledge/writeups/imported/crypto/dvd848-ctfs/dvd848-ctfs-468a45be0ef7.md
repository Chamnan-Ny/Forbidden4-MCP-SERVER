# Mind your Ps and Qs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D3EB401A94DDF930`
> Repository: Dvd848/CTFs
> Original path: 2021_picoCTF/Mind_your_Ps_and_Qs.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Mind_your_Ps_and_Qs.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** 

## Description

In RSA, a small e value can be problematic, but what about N? Can you decrypt this?

## Concept

In RSA, a small e value can be problematic, but what about N? Can you decrypt this?

## Objective

Reproduce the documented solution for Mind your Ps and Qs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

python, gmpy2

## Phases

### exploitation: Solution

n is small and can be factored into p and q: Output: The flag: <REDACTED_FLAG>

```python
from factordb.factordb import FactorDB
import gmpy2

c = 240986837130071017759137533082982207147971245672412893755780400885108149004760496
n = 831416828080417866340504968188990032810316193533653516022175784399720141076262857
e = 65537

f = FactorDB(n)
f.connect()
p, q = f.get_factor_list()
ph = (p-1)*(q-1)
d = gmpy2.invert(e, ph)
plaintext = pow(c, d, n)
print("Flag: {}".format(bytearray.fromhex(format(plaintext, 'x')).decode()))
```

### exploitation: Solution (command 2)

n is small and can be factored into p and q: Output: The flag: <REDACTED_FLAG>

```bash
┌──(user@kali)-[/media/sf_CTFs/pico/Mind_your_Ps_and_Qs]
└─$ python3 solve.py
Flag: <REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2021_picoCTF/Mind_your_Ps_and_Qs.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2021_picoCTF/Mind_your_Ps_and_Qs.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
