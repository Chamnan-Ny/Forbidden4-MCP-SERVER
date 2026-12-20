# HITCON CTF 2014: rsaha

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-15CBE24A2C13852B`
> Repository: ctfs/write-ups-2014
> Original path: hitcon-ctf-2014/rsaha/README.md
> Source: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/rsaha/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Hitcon CTF 2014
**Difficulty:** 

## Description

By studying the given code we learn that we have to enter the correct number 10 times, after which the program will give us the flag. The most important part is the following: The program gives us n, m 3 % n and (m + 1) 3 % n and asks us m in return. After some research on RSA encryption we notice that this encryption can be broken because we are given two encrypted messages. We know those messages are encrypted using the same key and related to each other. This is also known as a Franklin-Reiter Related Message Attack. This leads us to the next formula: We can use the extended Euclidean algorithm to calculate m from this formula. Here is a snippet of the Python code I wrote: This decrypts o

## Concept

By studying the given code we learn that we have to enter the correct number 10 times, after which the program will give us the flag. The most important part is the following: The program gives us n, m 3 % n and (m + 1) 3 % n and asks us m in return. After some research on RSA encryption we notice that this encryption can be broken because we are given two encrypted messages. We know those messages are encrypted using the same key and related to each other. This is also known as a Franklin-Reiter Related Message Attack. This leads us to the next formula: We can use the extended Euclidean algorithm to calculate m from this formula. Here is a snippet of the Python code I wrote: This decrypts o

## Objective

Reproduce the documented solution for HITCON CTF 2014: rsaha and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

netcat, python, strings

## Phases

### analysis: Write-up

By studying the given code we learn that we have to enter the correct number 10 times, after which the program will give us the flag. The most important part is the following: The program gives us n, m 3 % n and (m + 1) 3 % n and asks us m in return. After some research on RSA encryption we notice that this encryption can be broken because we are given two encrypted messages. We know those messages are encrypted using the same key and related to each other. This is also known as a Franklin-Reite

```py
def encrypt(bits, m):
    p = random_prime(bits)
    q = random_prime(bits)
    n = p * q
    assert m < n
    print n
    print m ** 3 % n
    print (m + 1) ** 3 % n
```

**Expected:** gives us n, m 3 % n and (m + 1) 3 % n and asks us m in return.

### analysis: Write-up (command 2)

By studying the given code we learn that we have to enter the correct number 10 times, after which the program will give us the flag. The most important part is the following: The program gives us n, m 3 % n and (m + 1) 3 % n and asks us m in return. After some research on RSA encryption we notice that this encryption can be broken because we are given two encrypted messages. We know those messages are encrypted using the same key and related to each other. This is also known as a Franklin-Reite

Documented artifact:
((m + 1) ** 3 +  2 * m ** 3 - 1) / ((m + 1) ** 3 - m ** 3 + 2) = m mod n

**Expected:** gives us n, m 3 % n and (m + 1) 3 % n and asks us m in return.

### analysis: Write-up (command 3)

By studying the given code we learn that we have to enter the correct number 10 times, after which the program will give us the flag. The most important part is the following: The program gives us n, m 3 % n and (m + 1) 3 % n and asks us m in return. After some research on RSA encryption we notice that this encryption can be broken because we are given two encrypted messages. We know those messages are encrypted using the same key and related to each other. This is also known as a Franklin-Reite

```py
# Return a triple `(g, x, y)` such that `ax + by = g = gcd(a, b)`.
def egcd(a, b):
  if a == 0:
    return (b, 0, 1)
  else:
    g, y, x = egcd(b % a, a)
    return (g, x - (b // a) * y, y)

m_n1 = m_31 + 2*m_3 - 1
m_n2 = m_31 - m_3 + 2
f = m_n1%n
g = m_n2%n
sol1 = egcd(f,n)
sol2 = egcd((1-n*sol1[2])*g/f,n)
m = sol2[1]
m2 = -m
if m < 0:
  m += n
# If it’s not really `m`, it’s the mod inv of `m`.
if (m ** 3 % n) != m_3:
  m = m2
if m < 0:
  m += n
```

**Expected:** gives us n, m 3 % n and (m + 1) 3 % n and asks us m in return.

## Source

- Repository: `ctfs/write-ups-2014`
- Path: `hitcon-ctf-2014/rsaha/README.md`
- Commit: `b02bcbb2737907dd0aa39c5d4df1d1e270958f54`
- URL: https://github.com/ctfs/write-ups-2014/blob/b02bcbb2737907dd0aa39c5d4df1d1e270958f54/hitcon-ctf-2014/rsaha/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
