# My Tailor is Rich

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E41D23C934CEF1E9`
> Repository: apoirrier/CTFs-writeups
> Original path: FCSC2022/Crypto/Tailor.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Tailor.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** FCSC 2022
**Difficulty:** 

## Description

Let encoded be the encoded password. We have the following relations: Given some y, y doesn't have a lot of antecedents by F (we can enumerate all possibilities). We can thus do a wild bruteforce: First we fix T. Then for every i, we check which character password[i] would verify the induction relation and we add it to the list of possible characters. This gives us some candidate passwords, we can eliminate more by computing password[0] = T - sum(password[1:]) and check if it is an ASCII character. If that is the case, then it means we have found a valid password, so we can add it to the list. We stop when we reach 8 possible passwords. Running time of the brute force is less than a minute.

## Concept

Reproduce the documented solution for My Tailor is Rich and recover the flag.

## Objective

Reproduce the documented solution for My Tailor is Rich and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Solution
- Solution (command 2)

## Tools

netcat, python, pwntools, strings

## Phases

### exploitation: Solution

Let encoded be the encoded password. We have the following relations: Given some y, y doesn't have a lot of antecedents by F (we can enumerate all possibilities). We can thus do a wild bruteforce: First we fix T. Then for every i, we check which character password[i] would verify the induction relation and we add it to the list of possible characters. This gives us some candidate passwords, we can eliminate more by computing password[0] = T - sum(password[1:]) and check if it is an ASCII charact

```python
T = sum(password)
encoded[0] = F(T)
encoded[i] = F((encoded[i-1]+password[i]) * i + T)
```

**Expected:** gives us some candidate passwords, we can eliminate more by computing password[0] = T - sum(password[1:]) and check if it is an ASCII character.

### exploitation: Solution (command 2)

Let encoded be the encoded password. We have the following relations: Given some y, y doesn't have a lot of antecedents by F (we can enumerate all possibilities). We can thus do a wild bruteforce: First we fix T. Then for every i, we check which character password[i] would verify the induction relation and we add it to the list of possible characters. This gives us some candidate passwords, we can eliminate more by computing password[0] = T - sum(password[1:]) and check if it is an ASCII charact

```python
import itertools
import string
from pwn import *

# Paste code of F and encode here

sh = remote("challenges.france-cybersecurity-challenge.fr", 2100)
code = sh.recvline().decode()
password = '"')[1].encode()
print(password)
candidates = []

for T in range(128*8):
    if F(T) == password[0]:
        possibles = [[] for _ in range(8)]
        for character in range(1,8):
            for c in string.ascii_letters:
                c = ord(c)
                if F((password[character-1] + c)*character + T) == password[character]:
                    possibles[character].append(c)
        for c in itertools.product(*possibles[1:]):
            if sum(c) > T or not bytes([T-sum(c)]).isascii():
                continue
            z0 = T - sum(c)
            candidate = bytes([z0]) + bytes(c)
            if encode(candidate) == password:
                
            
        if len(candidates) >= 8:
            break

print(candidates)

for x in candidates:
    sh.recvuntil(b">>> ")
    sh.sendline(x)
sh.interactive()
```

**Expected:** gives us some candidate passwords, we can eliminate more by computing password[0] = T - sum(password[1:]) and check if it is an ASCII character.

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `FCSC2022/Crypto/Tailor.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/FCSC2022/Crypto/Tailor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
