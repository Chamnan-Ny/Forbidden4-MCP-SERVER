# Obscurity fixed

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FF76E25A61E09236`
> Repository: C4T-BuT-S4D/m0leCon-2021-writeups
> Original path: crypto/Obscurity-fixed/README.md
> Source: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/crypto/Obscurity-fixed/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The second variant of the challenge. The unintended solution was fixed. Ok, now it became harder. First we notice that we've got only a short known plaitext of length 22 (ptm{ is a flag format): The stream cipher looks like a combination of a few LFSR ciphers. It's a well-known fact that the LFSR polynomial can be reconstructed with Berlekamp–Massey algorithm, and the combination of LFSRs can be represented as the single one LFSR. So we could try to run berlekamp_massey on the keystream, but it will fail. If we look at the code closely, we will notice the small variable u which affects the output bits. It depends on the LFSRs output and changes on the every bit: It looks like something like

## Concept

The second variant of the challenge. The unintended solution was fixed. Ok, now it became harder. First we notice that we've got only a short known plaitext of length 22 (ptm{ is a flag format): The stream cipher looks like a combination of a few LFSR ciphers. It's a well-known fact that the LFSR polynomial can be reconstructed with Berlekamp–Massey algorithm, and the combination of LFSRs can be represented as the single one LFSR. So we could try to run berlekamp_massey on the keystream, but it will fail. If we look at the code closely, we will notice the small variable u which affects the output bits. It depends on the LFSRs output and changes on the every bit: It looks like something like

## Objective

Reproduce the documented solution for Obscurity fixed and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

python, sage

## Phases

### exploitation: Solution

The second variant of the challenge. The unintended solution was fixed. Ok, now it became harder. First we notice that we've got only a short known plaitext of length 22 (ptm{ is a flag format): The stream cipher looks like a combination of a few LFSR ciphers. It's a well-known fact that the LFSR polynomial can be reconstructed with Berlekamp–Massey algorithm, and the combination of LFSRs can be represented as the single one LFSR. So we could try to run berlekamp_massey on the keystream, but it

Documented artifact:
Look, a new flag: ptm{

**Expected:** (-6658610176590470404853021, 1036253257551142714799835)

### exploitation: Solution (command 2)

The second variant of the challenge. The unintended solution was fixed. Ok, now it became harder. First we notice that we've got only a short known plaitext of length 22 (ptm{ is a flag format): The stream cipher looks like a combination of a few LFSR ciphers. It's a well-known fact that the LFSR polynomial can be reconstructed with Berlekamp–Massey algorithm, and the combination of LFSRs can be represented as the single one LFSR. So we could try to run berlekamp_massey on the keystream, but it

```python
u = (u+sum(outvec))//2
```

**Expected:** (-6658610176590470404853021, 1036253257551142714799835)

### exploitation: Solution (command 3)

The second variant of the challenge. The unintended solution was fixed. Ok, now it became harder. First we notice that we've got only a short known plaitext of length 22 (ptm{ is a flag format): The stream cipher looks like a combination of a few LFSR ciphers. It's a well-known fact that the LFSR polynomial can be reconstructed with Berlekamp–Massey algorithm, and the combination of LFSRs can be represented as the single one LFSR. So we could try to run berlekamp_massey on the keystream, but it

```python
def algorithm(stream):
    a = [None] * (len(stream) + 1)
    k = 1

    a[k - 1] = 1
    alpha = a[k - 1] * 2^(k - 1)

    f = (0, 2)
    g = (2^(k - 1), 1)

    def func(h):
        return alpha * h[1] - h[0]

    def add(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def multiply(x, y):
        return (x[0] * y, x[1] * y)

    def big_f(x):
        return max(abs(x[0]), abs(x[1]))

    def find_d(func):
        min_d, min_result = None, 1 << 1024

        for d in range(-10001, 10001 + 1, 2):
            if d == 0:
                continue

            result = func(d)

            if abs(result) < min_result:
                min_d, min_result = d, abs(result)

        return min_d

    for bit in stream:
        a[k] = bit
        alpha += a[k] * 2^k

        if func(g) % (2^(k + 1)) == 0:
            f = multiply(f, 2)
        elif big_f(g) < big_f(f):
            d = find_d(lambda d: big_f(add(f, multiply(g, d))))
            g, f = add(f, multiply(g, d)), multiply(g, 2)
        else:
            d = find_d(lambda d: big_f(add(g, multiply(f, d))))
            g, f = add(g, multiply(f, d)), multiply(f, 2)

        k += 1

    return g
```

**Expected:** (-6658610176590470404853021, 1036253257551142714799835)

## Source

- Repository: `C4T-BuT-S4D/m0leCon-2021-writeups`
- Path: `crypto/Obscurity-fixed/README.md`
- Commit: `006d5729cbe09da71fe07346b7fcaa90d97010fd`
- URL: https://github.com/C4T-BuT-S4D/m0leCon-2021-writeups/blob/006d5729cbe09da71fe07346b7fcaa90d97010fd/crypto/Obscurity-fixed/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
