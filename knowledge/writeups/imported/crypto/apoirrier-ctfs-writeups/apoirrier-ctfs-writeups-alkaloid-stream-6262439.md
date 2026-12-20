# Alkaloid Stream

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA7095BFD457ED34`
> Repository: apoirrier/CTFs-writeups
> Original path: PBCTF2021/Crypto/AlkaloidStream.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PBCTF2021/Crypto/AlkaloidStream.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** PBCTF 2021
**Difficulty:** 

## Description

The Python file encrypts the flag with a stream cipher. Let's denote ln the number of bits in the flag. The file creates a keystream of ln bits, and the encryption of the flag is xor(flag, keystream). While creating the keystream, it also creates some public data that we can use to recover the keystream. To get the flag, we thus need to understand how the keystream is created, then how we can recover it from the public data.

## Concept

Reproduce the documented solution for Alkaloid Stream and recover the flag.

## Objective

Reproduce the documented solution for Alkaloid Stream and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Full solution

## Tools

python, file

## Phases

### exploitation: Full solution

I'm reusing the functions given in the file. The outer for loop will find every key element and fill the key and keystream arrays. The inner j loop performs the computation of fake[i] as during the keystream generation, as we know all keys to compute it. Then the inner k loop searches which row in public has the fake value, and deduces from it the key value and keystream bit. Finally the xor operation is performed and the flag is recovered. Flag: <REDACTED_FLAG>

```python
with open("output.txt", "r") as f:
    c = bytes.fromhex(f.readline())
    c = bytes_to_bits(c)
    public = eval(f.read())

ln = len(public)
key = [0] * ln
keystream = [0] * ln
for i in range(ln-1,-1,-1):
    fake = 0
    for j in range(ln // 3):
        if i + j + 1 >= ln:
            break
        fake ^= key[i + j + 1]
    for k in range(ln):
        if fake in public[k]:
            if fake == public[k][0]:
                keystream[k] = 1
                key[i] = public[k][1]
            else:
                keystream[k] = 0
                key[i] = public[k][0]
            public[k] = [-1, -1]
            break

flag = bits_to_bytes(xor(keystream, c))
print(flag)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PBCTF2021/Crypto/AlkaloidStream.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PBCTF2021/Crypto/AlkaloidStream.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
