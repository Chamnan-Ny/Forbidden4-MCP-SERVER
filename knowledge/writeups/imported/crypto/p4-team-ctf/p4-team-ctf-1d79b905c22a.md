# Vigenere 3d (Crypto, 100p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D31F3B7BE4F3D658`
> Repository: p4-team/ctf
> Original path: 2017-12-09-seccon-quals/crypto_vigenere/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-12-09-seccon-quals/crypto_vigenere/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2017 12 09 Seccon Quals
**Difficulty:** 

## Description

Public 2017 12 09 seccon quals write-up for Vigenere 3d (Crypto, 100p).

## Concept

Public 2017 12 09 seccon quals write-up for Vigenere 3d (Crypto, 100p).

## Objective

Reproduce the documented solution for Vigenere 3d (Crypto, 100p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import sys
def _l(idx, s):
    return s[idx:] + s[:idx]
def main(p, k1, k2):
    s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdefghijklmnopqrstuvwxyz_{}"
    t = [[_l((i+j) % len(s), s) for j in range(len(s))] for i in range(len(s))]
    i1 = 0
    i2 = 0
    c = ""
    for a in p:
        c += t[s.find(a)][s.find(k1[i1])][s.find(k2[i2])]
        i1 = (i1 + 1) % len(k1)
        i2 = (i2 + 1) % len(k2)
    return c
print main(sys.argv[1], sys.argv[2], sys.argv[2][::-1])
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
python Vigenere3d.py <REDACTED_FLAG> **************
POR4dnyTLHBfwbxAAZhe}}ocZR3Cxcftw9
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
def decrypt(ct, k1, k2):
    s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789abcdefghijklmnopqrstuvwxyz_{}"
    t = [[_l((i + j) % len(s), s) for j in range(len(s))] for i in range(len(s))]
    i1 = 0
    i2 = 0
    decrypted = ""
    for a in ct:
        for c in s:
            if t[s.find(c)][s.find(k1[i1])][s.find(k2[i2])] == a:
                decrypted += c
                break
        i1 = (i1 + 1) % len(k1)
        i2 = (i2 + 1) % len(k2)
    return decrypted
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
def recover_key(known_prefix, ciphertex):
    final_key = ['*'] * 14
    for pos in range(7):
        for c in s:
            partial_candidate_key = ['*'] * 14
            partial_candidate_key[pos] = c
            partial_candidate_key[13 - pos] = c
            key = "".join(partial_candidate_key)
            res = encrypt(known_prefix, key, key[::-1])
            if res[pos] == ciphertex[pos]:
                final_key[pos] = c
                final_key[13 - pos] = c
                print "".join(final_key)
    return "".join(final_key)
```

## Source

- Repository: `p4-team/ctf`
- Path: `2017-12-09-seccon-quals/crypto_vigenere/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-12-09-seccon-quals/crypto_vigenere/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
