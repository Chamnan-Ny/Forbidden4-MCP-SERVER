# T-Rex

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1B37271905921EC`
> Repository: apoirrier/CTFs-writeups
> Original path: FCSC2022/Crypto/Trex.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Trex.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** FCSC 2022
**Difficulty:** 

## Description

The objective is to find the initial AES key, knowing the IV that is derived from the key. We have the following relation: As the number 31337 seems arbitrary, we guess that we need to invert the function R. I'm not sure if there is an arithmetic way to solve this. I did it by recovering the bits from the antecedent one by one.

## Concept

Reproduce the documented solution for T-Rex and recover the flag.

## Objective

Reproduce the documented solution for T-Rex and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, pycryptodome

## Phases

### exploitation: Solution

Indeed, I remarked that the bit 0 of R(x) is the same as bit 0 of x, thus I can easily recover bit 0 of the key. This is in fact a more general property: as bit i of 2x*x only depends on bits 0 to i-1 of x, we have the relation for all i: Thus we can easily find x_i by induction. Flag:

```python
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

with open("output.txt", "rb") as f:
    c = bytes.fromhex(f.read().decode())

IV = int.from_bytes(c[:16], "big")

def int_to_array(x):
    return [(x & (1 > i for i in range(16*8)]

def array_to_int(x):
    s = 0
    for i in range(16*8):
        if x[i]:
            s += 1 << i
    return s

def find_antecedant(y):
    current_x = y&1
    for l in range(1, 128):
        mod = 1 << (l+1)
        s_mod = 2*current_x*current_x % mod
        y_mod = y % mod
        current_x = (y_mod - s_mod) % mod
    return current_x

key = IV
for _ in range(31337):
    key = find_antecedant(key)

cipher = AES.new(int.to_bytes(key, 16, "big"), AES.MODE_CBC, iv=c[:16])
ptxt = cipher.decrypt(c[16:])
print(unpad(ptxt, 16))
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `FCSC2022/Crypto/Trex.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Trex.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
