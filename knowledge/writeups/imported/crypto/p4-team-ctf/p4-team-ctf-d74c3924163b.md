# Rot (Crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-471AE7F6D9CE2683`
> Repository: p4-team/ctf
> Original path: 2018-09-13_scs-ctf/crypto_xor/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-13_scs-ctf/crypto_xor/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2018 09 13 Scs CTF
**Difficulty:** 

## Description

Public 2018 09 13 scs ctf write-up for Rot (Crypto).

## Concept

Public 2018 09 13 scs ctf write-up for Rot (Crypto).

## Objective

Reproduce the documented solution for Rot (Crypto) and recover the flag.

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

**Expected:** JwxTBxELMFxDRUoaFU8BBwkAZz0tNjciQkZFMhEzQlpeEgMSBlQjFEoQXQAGEBYGDytLEFxdGhJf
UxYSRSg6YzQ8KkNGUDQKdl8fRQNMAxhVcRNdRBgLEx8MHRI2XFcRTBMEClIWAhA1PTcucyNWVUEy
DCURDlkVV1E+SSMDTRddGwIXQxAPLFFfR10JBE4PUzMKJTExI3MTUkNUMBZ2fBVDBkoC

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import string

def xor(a, b):
    return ''.join(chr(ord(ac) ^ ord(bc)) for ac, bc in zip(a, b))

data = 'JwxTBxELMFxDRUoaFU8BBwkAZz0tNjciQkZFMhEzQlpeEgMSBlQjFEoQXQAGEBYGDytLEFxdGhJfUxYSRSg6YzQ8KkNGUDQKdl8fRQNMAxhVcRNdRBgLEx8MHRI2XFcRTBMEClIWAhA1PTcucyNWVUEyDCURDlkVV1E+SSMDTRddGwIXQxAPLFFfR10JBE4PUzMKJTExI3MTUkNUMBZ2fBVDBkoC'.decode('base64')

print xor(data, 'scsctf_2018{')
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
...

def safe(x):
    return ''.join((c if 0x20 <= ord(c) < 0x7f else '.') for c in x)

print safe(xor(data, ('scsctf_2018{' + '\x00' * 31) * 100))
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
To demonstra.O....g=-67"BFE2.3BZ^....T#.J.]security mea._S..E(:c4I#.M.]had discover.N.S3.%11#s.RCT0.v|.C.J.

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
To demonstra.O....g=-67"BFE2.3BZ^....T#.J.]
security mea._S..E(:c4I#.M.]
had discover.N.S3.%11#s.RCT0.v|.C.J.

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
To demonstrate theg=-67"BFE2.3BZ^....T#.J.
security measures (:c4I#.M.
had discovered. Ro%11#s.RCT0.v|.C.J.

## Source

- Repository: `p4-team/ctf`
- Path: `2018-09-13_scs-ctf/crypto_xor/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-13_scs-ctf/crypto_xor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
