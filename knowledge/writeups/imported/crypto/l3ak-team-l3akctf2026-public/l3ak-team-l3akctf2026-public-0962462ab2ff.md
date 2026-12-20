# spn solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5298165FC0CBF8D3`
> Repository: L3AK-TEAM/L3akCTF2026-public
> Original path: crypto/spn/solution/README.md
> Source: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/crypto/spn/solution/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** L 3 AkCTF 2026 Public
**Difficulty:** 

## Description

We're given an encryption cipher that uses a substitution-permutation (SP) network. The substitution component uses the AES SBOX, which is highly nonlinear and should prevent differential trails. However, the permutation component has weak diffusion. In a strong SP network, each byte affects many bytes of the next round. But in this cipher, each round i involves only a simple bitwise rotation by i. A change in one byte affects at most two bytes of the next round. Sometimes that single bit doesn't affect all bytes even after all 25 rounds, which makes this cipher very exploitable. To actually exploit it, we can play around with the differentials. Suppose we have two messages, M1 and M2, that

## Concept

We're given an encryption cipher that uses a substitution-permutation (SP) network. The substitution component uses the AES SBOX, which is highly nonlinear and should prevent differential trails. However, the permutation component has weak diffusion. In a strong SP network, each byte affects many bytes of the next round. But in this cipher, each round i involves only a simple bitwise rotation by i. A change in one byte affects at most two bytes of the next round. Sometimes that single bit doesn't affect all bytes even after all 25 rounds, which makes this cipher very exploitable. To actually exploit it, we can play around with the differentials. Suppose we have two messages, M1 and M2, that

## Objective

Reproduce the documented solution for spn solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Author: kyc

## Phases

### analysis: Author: kyc

We're given an encryption cipher that uses a substitution-permutation (SP) network. The substitution component uses the AES SBOX, which is highly nonlinear and should prevent differential trails. However, the permutation component has weak diffusion. In a strong SP network, each byte affects many bytes of the next round. But in this cipher, each round i involves only a simple bitwise rotation by i. A change in one byte affects at most two bytes of the next round. Sometimes that single bit doesn'

Documented artifact:
M1
(byte 0)       ... (byte 15)
(b0) (b1) (b2) ... (b112) (b113) ... (b126) (b127)
0    1    1        1      0          1      0

M2
(byte 0)       ... (byte 15)
(b0) (b1) (b2) ... (b112) (b113) ... (b126) (b127)
0    1    1        1      0          0      1
                   *      *          *      *

**Expected:** (byte 0)       ... (byte 14)              (byte 15)
(b0) (b1) (b2) ... (b96) (b97) ... (b111) (b112) (b113) ... (b126) (b127)
                                          *      *      ... *      *
...
(byte 0)       ... (byte 14)              (byte 15)
(b0) (b1) (b2) ... (b96) (b97) ... (b111) (b112) (b113) ... (b126) (b127)
                                   *      *      *      ... *

## Source

- Repository: `L3AK-TEAM/L3akCTF2026-public`
- Path: `crypto/spn/solution/README.md`
- Commit: `ef5544013db8fd89ad49bac55544f9c0ad12d755`
- URL: https://github.com/L3AK-TEAM/L3akCTF2026-public/blob/ef5544013db8fd89ad49bac55544f9c0ad12d755/crypto/spn/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
