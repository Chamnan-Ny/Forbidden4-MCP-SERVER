# crypto 100 ure

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1E1885DE3754D16`
> Repository: p4-team/ctf
> Original path: 2016-02-05-sharif/crypto_100_ure/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/crypto_100_ure/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2016 02 05 Sharif
**Difficulty:** 

## Description

Universal ReEncryption ENG PL We have to change ciphertext in such way, that after decrypting plaintext is unchanged: We need to think about what task authors really want from us - in mathematical terms. r and s are random numbers, so if we substitute them with another numbers plaintext will surely be unchanged. So if we change (g^r, h^r, g^s, mh^s) to (g^x, h^x, g^y, mh^y) (for any x != r, y != s) then task is solved. We tried few possibilities, but after not very long time we came to good substitution: r -> r+r s -> r+s Our solver demonstrating that substitution (basic algebra is enough to prove it right) And our solution a': 3287406693040037454338117703746186185132137914785835752950604845

## Concept

Universal ReEncryption ENG PL We have to change ciphertext in such way, that after decrypting plaintext is unchanged: We need to think about what task authors really want from us - in mathematical terms. r and s are random numbers, so if we substitute them with another numbers plaintext will surely be unchanged. So if we change (g^r, h^r, g^s, mh^s) to (g^x, h^x, g^y, mh^y) (for any x != r, y != s) then task is solved. We tried few possibilities, but after not very long time we came to good substitution: r -> r+r s -> r+s Our solver demonstrating that substitution (basic algebra is enough to prove it right) And our solution a': 3287406693040037454338117703746186185132137914785835752950604845

## Objective

Reproduce the documented solution for crypto 100 ure and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- URE (Crypto, 100p)
- URE (Crypto, 100p) (command 2)

## Tools

python

## Phases

### analysis: URE (Crypto, 100p)

Universal ReEncryption ENG PL We have to change ciphertext in such way, that after decrypting plaintext is unchanged: We need to think about what task authors really want from us - in mathematical terms. r and s are random numbers, so if we substitute them with another numbers plaintext will surely be unchanged. So if we change (g^r, h^r, g^s, mh^s) to (g^x, h^x, g^y, mh^y) (for any x != r, y != s) then task is solved. We tried few possibilities, but after not very long time we came to good subs

```python
def solve(a, b, c, d, p):
    # a = g^r 
    # b = h^r
    # c = g^s
    # d = m*g^xs
    return [x%p for x in [
        a*a, # g^(r+r)
        b*b, # h^(r+r)
        a*c, # g^(r+s)
        d*b  # m*h^(r+s)
    ]]
```

### analysis: URE (Crypto, 100p) (command 2)

Universal ReEncryption ENG PL We have to change ciphertext in such way, that after decrypting plaintext is unchanged: We need to think about what task authors really want from us - in mathematical terms. r and s are random numbers, so if we substitute them with another numbers plaintext will surely be unchanged. So if we change (g^r, h^r, g^s, mh^s) to (g^x, h^x, g^y, mh^y) (for any x != r, y != s) then task is solved. We tried few possibilities, but after not very long time we came to good subs

```python
def solve(a, b, c, d, p):
    # a = g^r 
    # b = h^r
    # c = g^s
    # d = m*g^xs
    return [x%p for x in [
        a*a, # g^(r+r)
        b*b, # h^(r+r)
        a*c, # g^(r+s)
        d*b  # m*h^(r+s)
    ]]
```

## Source

- Repository: `p4-team/ctf`
- Path: `2016-02-05-sharif/crypto_100_ure/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2016-02-05-sharif/crypto_100_ure/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
