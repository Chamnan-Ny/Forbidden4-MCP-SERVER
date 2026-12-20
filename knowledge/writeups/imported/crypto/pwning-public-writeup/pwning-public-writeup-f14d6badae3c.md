# 0KPR00F

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7569EE946AE536F6`
> Repository: pwning/public-writeup
> Original path: rwctf2023/crypto_0KPR00F/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/crypto_0KPR00F/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** Rwctf 2023
**Difficulty:** 

## Description

This challenge takes py_pairing, with no changes, and adds the file task.py to it. task.py sets up a server that provides some values to the user, PKC and PKCa and the user is expected to find 3 values PiC, PiCa, and PiH that satisfy certain constraints. These constraints are related to elliptic curve pairings. The specific values PKC and PKCa are chosen by picking random numbers t and a, and computing the following multiplications (using the notation [foo]bar to mean multiply the elliptic curve point bar by the scalar foo): PKC[0] = [t^0]G1, PKC[1] = [t^1]G1, ... PKC[6] = [t^6]G1 PKCa[0] = [a t^0]G1, PKCa[1] = [a t^1]G1, ... PKCa[6] = [a t^6]G1 Additionally, two other values are computed, but not revealed to the user: VKa = [a]G2 VKz = [(t-1)(t-2)(t-3)(t-4)]G2 The user is expected to find 3 values PiC, PiCa, and PiH such that: pairing(VKa, PiC) = pairing(G2, PiCa) pairing(G2, PiC) = pai

## Concept

This challenge takes py_pairing, with no changes, and adds the file task.py to it. task.py sets up a server that provides some values to the user, PKC and PKCa and the user is expected to find 3 values PiC, PiCa, and PiH that satisfy certain constraints. These constraints are related to elliptic curve pairings. The specific values PKC and PKCa are chosen by picking random numbers t and a, and computing the following multiplications (using the notation [foo]bar to mean multiply the elliptic curve point bar by the scalar foo): PKC[0] = [t^0]G1, PKC[1] = [t^1]G1, ... PKC[6] = [t^6]G1 PKCa[0] = [a t^0]G1, PKCa[1] = [a t^1]G1, ... PKCa[6] = [a t^6]G1 Additionally, two other values are computed, but not revealed to the user: VKa = [a]G2 VKz = [(t-1)(t-2)(t-3)(t-4)]G2 The user is expected to find 3 values PiC, PiCa, and PiH such that: pairing(VKa, PiC) = pairing(G2, PiCa) pairing(G2, PiC) = pai

## Objective

Reproduce the documented solution for 0KPR00F and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

Going forward, I will refer to pairing(x, y) by the notation e(x, y). To solve this challenge, we need to first know a little bit about elliptic curve pairings. Skipping over a lot of details, the following facts are helpful: e(x + y, z) = e(x, z) * e(y, z) e(x, y + z) = e(x, y) * e(x, z) This is known as "bilinearity". Note that addition and multiplication of these variables here is not the regular real number addition/multiplication, but in the elliptic curve world, since the arguments to e ar

Documented artifact:
e(G2, PiC) = e(VKz, PiH)
           = e([(t-1)(t-2)(t-3)(t-4)]G2, PiH)
           = e(G2, PiH) ^ ((t-1)(t-2)(t-3)(t-4))
           = e(G2, [t^4 - 10 t^3 + 35 t^2 - 50 t + 24]PiH)
           = e(G2, [t^4 - 10 t^3 + 35 t^2 - 50 t + 24]G1)

### exploitation: Solution (command 2)

Going forward, I will refer to pairing(x, y) by the notation e(x, y). To solve this challenge, we need to first know a little bit about elliptic curve pairings. Skipping over a lot of details, the following facts are helpful: e(x + y, z) = e(x, z) * e(y, z) e(x, y + z) = e(x, y) * e(x, z) This is known as "bilinearity". Note that addition and multiplication of these variables here is not the regular real number addition/multiplication, but in the elliptic curve world, since the arguments to e ar

Documented artifact:
e(G2, PiCa) = e(VKa, PiC)
            = e([a]G2, PiC)
            = e(G2, PiC)^a
            = e(G2, [a]PiC)

### exploitation: Solution (command 3)

Going forward, I will refer to pairing(x, y) by the notation e(x, y). To solve this challenge, we need to first know a little bit about elliptic curve pairings. Skipping over a lot of details, the following facts are helpful: e(x + y, z) = e(x, z) * e(y, z) e(x, y + z) = e(x, y) * e(x, z) This is known as "bilinearity". Note that addition and multiplication of these variables here is not the regular real number addition/multiplication, but in the elliptic curve world, since the arguments to e ar

Documented artifact:
Congratulations,Here is flag:<REDACTED_FLAG>

## Source

- Repository: `pwning/public-writeup`
- Path: `rwctf2023/crypto_0KPR00F/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/crypto_0KPR00F/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
