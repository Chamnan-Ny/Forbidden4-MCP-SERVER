# Feistel (crypto, 300p)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-66AF63D13E53396E`
> Repository: p4-team/ctf
> Original path: 2018-09-15-trendmicro/crypto_feistel/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-15-trendmicro/crypto_feistel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2018 09 15 Trendmicro
**Difficulty:** 

## Description

Public 2018 09 15 trendmicro write-up for Feistel (crypto, 300p).

## Concept

Public 2018 09 15 trendmicro write-up for Feistel (crypto, 300p).

## Objective

Reproduce the documented solution for Feistel (crypto, 300p) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
C1 = PT1 ^ PT2 ^ K1
C2 = C1 ^ P2 ^ K2 = (PT1 ^ PT2 ^ K1) ^ P2 ^ K2 = PT1 ^ K1 ^ K2
C3 = C1 ^ C2 ^ K3 = (PT1 ^ PT2 ^ K1) ^ (PT1 ^ K1 ^ K2) ^ K3 = PT2 ^ K2 ^ K3
C4 = C2 ^ C3 ^ K4 = (PT1 ^ K1 ^ K2) ^ (PT2 ^ K2 ^ K3) ^ K4 = PT1 ^ PT2 ^ K1 ^ K3 ^ K4
C5 = C4 ^ C3 ^ K5 = ... = PT1 ^ K1 ^ K2 ^ K4 ^ K5

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from crypto_commons.generic import long_to_bytes, chunk, is_printable

def main():
    pt = '010000010110111000100000011000010111000001110000011011000110010100100000011000010110111001100100001000000110000101101110001000000110111101110010011000010110111001100111011001010010000001110111011001010110111001110100001000000111010001101111001000000101010001110010011001010110111001100100'
    ct = '000100100011000101110101001101100110001100110001001110100011110101100000011110010010111000110011001110000000110100100101011111000011000000100001010000100110011100100001011000000111001101110100011011100110000000100000011011010110001001100100001011010110111001100110001010110110110101110001'
    flag = '000000110000111001011100001000000001100100101100000100100111111000001001000001100000001100001001000100100010011101001010011000010111100100100010010101110100010001000010010101010100010101111111010001000110000001101001011111110111100001100101011000010010001001001011011000100111001001101011'
    print(long_to_bytes(int(pt, 2)))
    pt1, pt2 = tuple(map(lambda x: int(x, 2), chunk(pt, len(ct) / 2)))
    ct1, ct2 = tuple(map(lambda x: int(x, 2), chunk(ct, len(ct) / 2)))
    f1, f2 = tuple(map(lambda x: int(x, 2), chunk(flag, len(ct) / 2)))
    for x in [pt1, pt2, pt1 ^ pt2]:
        for y in [ct1, ct2, ct1 ^ ct2]:
            for z in [f1, f2, f1 ^ f2]:
                result = long_to_bytes(x ^ y ^ z)
                if is_printable(result):
                    print(result)

main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2018-09-15-trendmicro/crypto_feistel/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2018-09-15-trendmicro/crypto_feistel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
