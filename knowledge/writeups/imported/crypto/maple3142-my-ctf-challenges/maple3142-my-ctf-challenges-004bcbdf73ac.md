# ffmac

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-36F906D968DA16D9`
> Repository: maple3142/My-CTF-Challenges
> Original path: AlpacaHack Round 9/ffmac/README.md
> Source: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AlpacaHack%20Round%209/ffmac/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** My CTF Challenges
**Difficulty:** 

## Description

just a simple message authentication code based on finite fields.

## Concept

just a simple message authentication code based on finite fields.

## Objective

Reproduce the documented solution for ffmac and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

This challenge is about a custom MAC scheme based on finite field of $\mathbb{F}_{p^k}$ where $p=2^{127}-1$ and $k=16$. The MAC function ffmac is defined as below: It is just a complicated way to compute $c_1 x^{2^{127}} + c_2$ where $c_1, c_2$ are some secret constants derived from the key. Notice that $2^{127}=p+1$, then the MAC function $f(x)=c_1 x^{p+1}+c_2$. Note that the map $x \rightarrow x^p$ is a Frobenius endomorphism of the field, which is a linear map represented by a $k \times k$ ma

```python
def ffmac(key, x):
    k1, k2, k3, k4, k5, k6 = key
    l, r = k1, x
    for i in range(127):
        if i % 2:
            r = r * l * k2
            l = l * l
        else:
            l = l * r * k3
            r = r * r
        l, r = r, l
    return k4 * l + k5 * r * x + k6
```

**Expected:** output pairs to solve for a $k \times q$ matrix $M$, which is equivalent to the keyed MAC function.

## Source

- Repository: `maple3142/My-CTF-Challenges`
- Path: `AlpacaHack Round 9/ffmac/README.md`
- Commit: `7b3e786a2c20812f4da23536c7817bdfe8113dd6`
- URL: https://github.com/maple3142/My-CTF-Challenges/blob/7b3e786a2c20812f4da23536c7817bdfe8113dd6/AlpacaHack%20Round%209/ffmac/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
