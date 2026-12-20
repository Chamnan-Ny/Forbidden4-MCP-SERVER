# plane or exchange

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F03E567725F38BBD`
> Repository: dicegang/dicectf-quals-2026-challenges
> Original path: crypto/plane-or-exchange/solve.py
> Source: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/crypto/plane-or-exchange/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Dicectf Quals 2026 Challenges
**Difficulty:** 

## Description

factorize the polynomials and divide alice_poly / public_poly then, look up the prime knots corresponding to the remaining factors, and find the trefoil and k10n163 shared_secret = '4ce5bc3bb44ed4018cae38ffcda94bc08b85d79f0e71a012a74549c82ac91a82'

## Concept

factorize the polynomials and divide alice_poly / public_poly then, look up the prime knots corresponding to the remaining factors, and find the trefoil and k10n163 shared_secret = '4ce5bc3bb44ed4018cae38ffcda94bc08b85d79f0e71a012a74549c82ac91a82'

## Objective

Use the documented plane or exchange script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- plane or exchange
- crypto

## Phases

### analysis: Review the documented script

factorize the polynomials and divide alice_poly / public_poly then, look up the prime knots corresponding to the remaining factors, and find the trefoil and k10n163 shared_secret = '4ce5bc3bb44ed4018cae38ffcda94bc08b85d79f0e71a012a74549c82ac91a82'

**Expected:** The script's inputs and assumptions match the target.

### exploitation: plane or exchange

Run the documented plane or exchange script with challenge-specific values.

```python
import protocol
import hashlib

def xor_bytes(data: bytes, key: bytes) -> bytes:
    return bytes(a ^ b for a, b in zip(data, key))

ct = '288cdf5ecf3eb860e2cb6790bff63baceaebb6ed511cd94dd0753bac59962ef0cd171231dc406ac3cdc2ff299d78390ff3'
alice_public = [[8, 15, 7, 26, 1, 4, 2, 12, 9, 18, 23, 25, 24, 14, 13, 16, 0, 3, 11, 10, 5, 20, 6, 21, 19, 17, 22], [5, 2, 23, 3, 25, 9, 26, 8, 24, 7, 14, 18, 12, 4, 20, 21, 6, 1, 19, 22, 10, 0, 16, 17, 15, 11, 13]]
bob_public = [[26, 9, 21, 4, 28, 8, 20, 7, 27, 1, 13, 25, 22, 17, 6, 15, 24, 3, 12, 29, 11, 16, 10, 0, 18, 2, 14, 5, 19, 23], [5, 18, 28, 27, 25, 19, 23, 13, 21, 24, 16, 15, 8, 29, 14, 11, 26, 22, 9, 7, 10, 3, 2, 6, 0, 12, 17, 20, 1, 4]]
public_info = [[11, 0, 2, 4, 8, 3, 1, 10, 7, 6, 9, 5], [1, 9, 8, 10, 11, 7, 4, 6, 5, 3, 2, 0]]

alice_invariant = protocol.calculate(alice_public)
public_invariant = protocol.calculate(public_info)

print('alice invariant', alice_invariant)
print('public invariant', public_invariant)

# factorize the polynomials and divide alice_poly / public_poly
# then, look up the prime knots corresponding to the remaining factors,
# and find the trefoil and k10n163

trefoil = [[2,3,4,0,1],[0,1,2,3,4]]
k10n163 = [[x-1 for x in y] for y in [*zip(*eval('{3, 10}, {2, 8}, {1, 4}, {5, 3}, {4, 9}, {7, 2}, {8, 6}, {10, 7}, {9, 5}, {6, 1}'.replace('{', '[').replace('}', ']')))]]
alice_private = protocol.connect(trefoil, k10n163)

shared_secret = protocol.derive_shared_secret(alice_private, bob_public)
# shared_secret = '4ce5bc3bb44ed4018cae38ffcda94bc08b85d79f0e71a012a74549c82ac91a82'

flag = xor_bytes(bytes.fromhex(ct), bytes.fromhex(shared_secret) + bytes.fromhex(hashlib.sha256(bytes.fromhex(shared_secret)).hexdigest()))

print(flag.decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `dicegang/dicectf-quals-2026-challenges`
- Path: `crypto/plane-or-exchange/solve.py`
- Commit: `308891d205d5d16329b0c0e888f430f73b35d54b`
- URL: https://github.com/dicegang/dicectf-quals-2026-challenges/blob/308891d205d5d16329b0c0e888f430f73b35d54b/crypto/plane-or-exchange/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
