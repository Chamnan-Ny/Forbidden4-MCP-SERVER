# Mind your Ps and Qs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3ECC9FD3FAF33F6F`
> Repository: Cajac/picoCTF-Writeups
> Original path: picoCTF_2021/Cryptography/Mind_your_Ps_and_Qs.md
> Source: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Cryptography/Mind_your_Ps_and_Qs.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** picoCTF
**Difficulty:** medium

## Description

Challenge link: https://learn.cylabacademy.org/library/162

## Concept

Challenge link: https://learn.cylabacademy.org/library/162

## Objective

Reproduce the documented solution for Mind your Ps and Qs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge information
- Solution
- Factorize n into p and q
- Factorize n into p and q (command 2)

## Tools

python, file, gmpy2

## Phases

### analysis: Challenge information

Challenge link: https://learn.cylabacademy.org/library/162

**Expected:** Level: Medium
Points: 20
Tags: picoCTF 2021, Cryptography
Meta Tags: Walkthrough, Walk-through, Write-up, Writeup
Author: SARA

Description:
In RSA, a small e value can be problematic, but what about N? 
Can you decrypt this? values

Hints:
1. Bits are expensive, I used only a little bit over 100 to save money

### exploitation: Solution

Let's start by looking at what we were given in the values file We have a cipher text c, a modulus number n and the public key exponent e. To solve this we need to factorize n into the primes p and q.

**Expected:** Decrypt my super sick RSA:
c: 240986837130071017759137533082982207147971245672412893755780400885108149004760496
n: 831416828080417866340504968188990032810316193533653516022175784399720141076262857
e: 65537

### analysis: Factorize n into p and q

Luckily smarter people than me have done that for us in FactorDB. And yes, the n value can be found there. If we want to script this we can use the factordb-python CLI Let's make sure it's working before continuing We are good to go!

```python
#!/usr/bin/python

from factordb.factordb import FactorDB

n = 831416828080417866340504968188990032810316193533653516022175784399720141076262857

f = FactorDB(n)
f.connect()
p, q = f.get_factor_list()

print(f"p = {p} and q = {q}")
```

### analysis: Factorize n into p and q (command 2)

Luckily smarter people than me have done that for us in FactorDB. And yes, the n value can be found there. If we want to script this we can use the factordb-python CLI Let's make sure it's working before continuing We are good to go!

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Cryptography/Mind_your_Ps_and_Qs]
└─$ ~/python_venvs/gmpy2/bin/python factorize.py
p = 1593021310640923782355996681284584012117 and q = 521911930824021492581321351826927897005221
```

### flag_recovery: Decrypt the flag

Next, we decrypt the message with some help of gmpy2 Finally, we run this script to get the flag For additional information, please see the references below.

```python
#!/usr/bin/python

from factordb.factordb import FactorDB
from gmpy2 import invert

# Given in the challenge
c = 240986837130071017759137533082982207147971245672412893755780400885108149004760496
n = 831416828080417866340504968188990032810316193533653516022175784399720141076262857
e = 65537

def decrypt(c, p, q, e):
     ph = (p-1) * (q-1)
     d = invert(e, ph)
     n = p * q
     return pow(c, d, n)

# Factorize n into p and q
f = FactorDB(n)
f.connect()
p, q = f.get_factor_list()

# Decrypt the flag
flag = decrypt(c, p, q, e)
print(bytes.fromhex(format(flag, 'x')).decode())
```

### flag_recovery: Decrypt the flag (command 2)

Next, we decrypt the message with some help of gmpy2 Finally, we run this script to get the flag For additional information, please see the references below.

```bash
┌──(kali㉿kali)-[/mnt/…/picoCTF/picoCTF_2021/Cryptography/Mind_your_Ps_and_Qs]
└─$ ~/python_venvs/gmpy2/bin/python decrypt.py
<REDACTED_FLAG>
```

## Source

- Repository: `Cajac/picoCTF-Writeups`
- Path: `picoCTF_2021/Cryptography/Mind_your_Ps_and_Qs.md`
- Commit: `294db2d7d9e1280a11735a2e0d68c72338fec598`
- URL: https://github.com/Cajac/picoCTF-Writeups/blob/294db2d7d9e1280a11735a2e0d68c72338fec598/picoCTF_2021/Cryptography/Mind_your_Ps_and_Qs.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
