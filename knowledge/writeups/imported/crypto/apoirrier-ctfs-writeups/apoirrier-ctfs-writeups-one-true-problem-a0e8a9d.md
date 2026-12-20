# One True Problem

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-60DCBEA7171893F1`
> Repository: apoirrier/CTFs-writeups
> Original path: UTCTF2020/One True Problem.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/UTCTF2020/One%20True%20Problem.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** UTCTF 2020
**Difficulty:** 

## Description

Two of my friends were arguing about which CTF category is the best, but they encrypted it because they didn't want anyone to see. Lucky for us, they reused the same key; can you recover it? Here are the ciphertexts: 213c234c2322282057730b32492e720b35732b2124553d354c22352224237f1826283d7b0651 3b3b463829225b3632630b542623767f39674431343b353435412223243b7f162028397a103e

## Concept

Reproduce the documented solution for One True Problem and recover the flag.

## Objective

Reproduce the documented solution for One True Problem and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python

## Phases

### exploitation: Solution

From the name and the size of the ciphertexts I deduce this is a two time pad (One Time Pad with key reused). Therefore the plaintexts P1 and P2 are linked with the equation: (with C1, C2 being the ciphertexts). As we know the key probably begins by utflag, we can XOR this string with C1 and C2. This works, and yields the beginning of both plaintexts. Then by guessing the next characters in one plaintext, one is able to decrypt the other and guess the whole plaintexts. Here for example next char

Documented artifact:
P1: THE B wS+iR+S
u
l_8
[&q
P2: NO THE{C+tV_Gd6Z0

### exploitation: Solution (command 2)

From the name and the size of the ciphertexts I deduce this is a two time pad (One Time Pad with key reused). Therefore the plaintexts P1 and P2 are linked with the equation: (with C1, C2 being the ciphertexts). As we know the key probably begins by utflag, we can XOR this string with C1 and C2. This works, and yields the beginning of both plaintexts. Then by guessing the next characters in one plaintext, one is able to decrypt the other and guess the whole plaintexts. Here for example next char

```python
C1 = "213c234c2322282057730b32492e720b35732b2124553d354c22352224237f1826283d7b0651"
C2 = "3b3b463829225b3632630b542623767f39674431343b353435412223243b7f162028397a103e"

C1_ = bytes.fromhex(C1)
C2_ = bytes.fromhex(C2)

P = [ord(c) for c in 'NO THE ']
print(P)
xor = [C1_[i] ^ C2_[i] for i in range(len(C1_))]
for i in range(len(P)):
    xor[i] ^= P[i]

print("".join([chr(i) for i in xor])[:len(P)])
```

### exploitation: Solution (command 3)

From the name and the size of the ciphertexts I deduce this is a two time pad (One Time Pad with key reused). Therefore the plaintexts P1 and P2 are linked with the equation: (with C1, C2 being the ciphertexts). As we know the key probably begins by utflag, we can XOR this string with C1 and C2. This works, and yields the beginning of both plaintexts. Then by guessing the next characters in one plaintext, one is able to decrypt the other and guess the whole plaintexts. Here for example next char

Documented artifact:
P1 = THE BEST CTF CATEGORY IS CRYPTOGRAPHY!
P2 = NO THE BEST ONE IS BINARY EXPLOITATION

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `UTCTF2020/One True Problem.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/UTCTF2020/One%20True%20Problem.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
