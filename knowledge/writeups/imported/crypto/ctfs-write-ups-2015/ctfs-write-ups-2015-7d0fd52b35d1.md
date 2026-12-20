# Boston Key Party CTF 2015: Wood Island

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AF00F80CED355518`
> Repository: ctfs/write-ups-2015
> Original path: boston-key-party-2015/crypto/wood-island/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/crypto/wood-island/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Boston Key Party 2015
**Difficulty:** 

## Description

by epochfail The task was to forge an ElGamal signature of a fixed string, given a collection of signatures. We are also provided with the prime, p, and generator element g: the public parameters of an ElGamal signing system. The server reads the signed message as a tuple, (r, s, m), verifying that the signature is valid and not one of the provided strings. If the message checks out (m == "There is no need to be upset"), it will send the flag.

## Concept

From Wikipedia, we know that ElGamal signature values are constructed from a private key, x, and a randomly chosen number, k. Then, the r value is simply r := gk (mod p). It also mentions that, if k is reused, the signature scheme can be broken with a pair of signatures using the same k. This is the case with signatures we have been given: some values of r, and therefore k, are reused: In theory, this is enough to break the signature scheme. But, turns out that two of these signatures are invalid. Consulting with the author... I didn't say they were CORRECT signatures :) And so we use elgamal_verify() from the provided dsa.py to filter out invalid tuples. In the end, the tuple with 15596...

## Objective

Reproduce the documented solution for Boston Key Party CTF 2015: Wood Island and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Analysis
- Actually solving
- Actually solving (command 2)
- Actually solving (command 3)

## Tools

python, strings, file

## Phases

### analysis: Analysis

From Wikipedia, we know that ElGamal signature values are constructed from a private key, x, and a randomly chosen number, k. Then, the r value is simply r := gk (mod p). It also mentions that, if k is reused, the signature scheme can be broken with a pair of signatures using the same k. This is the case with signatures we have been given: some values of r, and therefore k, are reused: In theory, this is enough to break the signature scheme. But, turns out that two of these signatures are invali

Documented artifact:
~/ctf/bkpctf/wood-island $ grep -o '"r": [^,]*' sigs.txt  | sort | uniq -dc
      2 "r": 1559657422442360433717...  # Truncated for brevity
      2 "r": 2403055148312205362471...
      2 "r": 7642569978590436429035...

### analysis: Actually solving

From Wikipedia, we know that a signature is correct iff H(m) = xr + sk (mod p-1). Since we have two examples with known (r, s, m) and equal k, we get a system of equations: Now we can solve it for x, the private key: We now construct a correct signature: The full signature is thus:

Documented artifact:
H(m_1) = x * r_1 + s_1 * k (mod p-1)
H(m_2) = x * r_2 + s_2 * k (mod p-1)

**Expected:** {"s": 3014878633137287394124127653489873288159630923151976475367110860665823037637967007108548419033983397235634088548630635608460601426846110437988798187839907543732012712339535128402199579515311964117424119775352438560229969973347567270238554852248811372675535769778593411780705689239120513635405191218285465254686432764036553625872828345641530781048387734401408069865444002089832141092673760743216330502251238391118869141618294878380090970580806911379005579922080899099717770415409502899325918107535114908790355754386169519151299225168135323147286722969796080575358595404216685633122420151399732715276797035035494161809, "r": 125, "m": "There is no need to be upset"}

### analysis: Actually solving (command 2)

From Wikipedia, we know that a signature is correct iff H(m) = xr + sk (mod p-1). Since we have two examples with known (r, s, m) and equal k, we get a system of equations: Now we can solve it for x, the private key: We now construct a correct signature: The full signature is thus:

```python
# Assume m1, m2 have been hashed and modded.
half = (p - 1) / 2
k = (modinv(s1 - s2, half) * (m1 - m2)) % (p - 1)
assert r1 % p == pow(g, k, p)  # Fails
assert r1 % p == pow(g, k + half, p)  # Succeeds
k += half  # Use this one.
```

**Expected:** {"s": 3014878633137287394124127653489873288159630923151976475367110860665823037637967007108548419033983397235634088548630635608460601426846110437988798187839907543732012712339535128402199579515311964117424119775352438560229969973347567270238554852248811372675535769778593411780705689239120513635405191218285465254686432764036553625872828345641530781048387734401408069865444002089832141092673760743216330502251238391118869141618294878380090970580806911379005579922080899099717770415409502899325918107535114908790355754386169519151299225168135323147286722969796080575358595404216685633122420151399732715276797035035494161809, "r": 125, "m": "There is no need to be upset"}

### analysis: Actually solving (command 3)

From Wikipedia, we know that a signature is correct iff H(m) = xr + sk (mod p-1). Since we have two examples with known (r, s, m) and equal k, we get a system of equations: Now we can solve it for x, the private key: We now construct a correct signature: The full signature is thus:

```python
# We have m1 = x*r + k*s1, thus:
xr = (m1 - k * s1) % (p-1)
# Again, account for shared factor of 2:
x = modinv(r1 / 2, half) * (xr / 2)
x += half
x %= p-1
```

**Expected:** {"s": 3014878633137287394124127653489873288159630923151976475367110860665823037637967007108548419033983397235634088548630635608460601426846110437988798187839907543732012712339535128402199579515311964117424119775352438560229969973347567270238554852248811372675535769778593411780705689239120513635405191218285465254686432764036553625872828345641530781048387734401408069865444002089832141092673760743216330502251238391118869141618294878380090970580806911379005579922080899099717770415409502899325918107535114908790355754386169519151299225168135323147286722969796080575358595404216685633122420151399732715276797035035494161809, "r": 125, "m": "There is no need to be upset"}

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `boston-key-party-2015/crypto/wood-island/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/boston-key-party-2015/crypto/wood-island/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
