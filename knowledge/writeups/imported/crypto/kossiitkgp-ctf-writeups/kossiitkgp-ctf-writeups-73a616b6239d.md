# Easy calc

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2DFB3F43E6927C1D`
> Repository: kossiitkgp/ctf-writeups
> Original path: WaniCTF_2024/crypto/Easy_calc/README.md
> Source: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/WaniCTF_2024/crypto/Easy_calc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** WaniCTF 2024
**Difficulty:** 

## Description

!! We weren't able to solve this during the CTF !! so basically the encryption algorithm is using an AES cipher using s as the key, and given p and A we have to get the value of s this is the algorithm used to generate A that we have to crack taking some dry runs: $$ u = s(p-1) \mod p \newline u = s(p - s - 2) \mod p \newline u = s(p - s^2 - 2s - 3) \mod p \newline $$ and so on this gives us something like the series $\sum\_{i=1}^{p-1} is^{p-i} \mod p$ which is an AGP solving this AGP gave me $$ \frac {s(s^p - s)}{(s-1)^2} - \frac {s(p-1)}{(s-1)}\mod p $$ at this point I was stumped because I had no idea how to solve for $s$ with the $s^p$ term in the expression, I remembered seeing a consid

## Concept

!! We weren't able to solve this during the CTF !! so basically the encryption algorithm is using an AES cipher using s as the key, and given p and A we have to get the value of s this is the algorithm used to generate A that we have to crack taking some dry runs: $$ u = s(p-1) \mod p \newline u = s(p - s - 2) \mod p \newline u = s(p - s^2 - 2s - 3) \mod p \newline $$ and so on this gives us something like the series $\sum\_{i=1}^{p-1} is^{p-i} \mod p$ which is an AGP solving this AGP gave me $$ \frac {s(s^p - s)}{(s-1)^2} - \frac {s(p-1)}{(s-1)}\mod p $$ at this point I was stumped because I had no idea how to solve for $s$ with the $s^p$ term in the expression, I remembered seeing a consid

## Objective

Reproduce the documented solution for Easy calc and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Approach

## Tools

python

## Phases

### analysis: Approach

!! We weren't able to solve this during the CTF !! so basically the encryption algorithm is using an AES cipher using s as the key, and given p and A we have to get the value of s this is the algorithm used to generate A that we have to crack taking some dry runs: $$ u = s(p-1) \mod p \newline u = s(p - s - 2) \mod p \newline u = s(p - s^2 - 2s - 3) \mod p \newline $$ and so on this gives us something like the series $\sum\_{i=1}^{p-1} is^{p-i} \mod p$ which is an AGP solving this AGP gave me $$

```py
u = 0
    for i in range(p):
        u += p - i
        u *= s
        u %= p
```

## Source

- Repository: `kossiitkgp/ctf-writeups`
- Path: `WaniCTF_2024/crypto/Easy_calc/README.md`
- Commit: `6bf2baabd59a04a140692ba724ae05ba08198d00`
- URL: https://github.com/kossiitkgp/ctf-writeups/blob/6bf2baabd59a04a140692ba724ae05ba08198d00/WaniCTF_2024/crypto/Easy_calc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
