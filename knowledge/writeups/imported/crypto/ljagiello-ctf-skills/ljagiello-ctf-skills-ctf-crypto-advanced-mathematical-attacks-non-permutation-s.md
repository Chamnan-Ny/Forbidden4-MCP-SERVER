# CTF Crypto - Advanced Mathematical Attacks - Non-Permutation S-box Collision Attack (Nullcon 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C7ED6FD8754D956`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/advanced-math.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#non-permutation-s-box-collision-attack-nullcon-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Detection: Check if S-box is a permutation: Attack: For each key byte position k (0-15): 1. Try all 256 values v: encrypt two plaintexts differing by delta at position k 2. When ct1 == ct2: S-box input at position k was in the collision set {c0, c1} 3. Deduce: key[k] = v ^ round_const OR key[k] = v ^ round_const ^ delta 4. 2-way ambiguity per byte -> 2^16 = 65,536 candidates, brute-force locally

## Concept

Apply the documented Non-Permutation S-box Collision Attack (Nullcon 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Non-Permutation S-box Collision Attack (Nullcon 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Detection: Check if S-box is a permutation: Attack: For each key byte position k (0-15): 1. Try all 256 values v: encrypt two plaintexts differing by delta at position k 2. When ct
- Non-Permutation S-box Collision Attack (Nullcon 2026)

## Tools

python

## Phases

### analysis: Recognize Non-Permutation S-box Collision Attack (Nullcon 2026)

Detection: Check if S-box is a permutation: Attack: For each key byte position k (0-15): 1. Try all 256 values v: encrypt two plaintexts differing by delta at position k 2. When ct1 == ct2: S-box input at position k was in the collision set {c0, c1} 3. Deduce: key[k] = v ^ round_const OR key[k] = v ^ round_const ^ delta 4. 2-way ambiguity per byte -> 2^16 = 65,536 candidates, brute-force locally

### exploitation: Non-Permutation S-box Collision Attack (Nullcon 2026)

Apply the documented non-permutation s-box collision attack (nullcon 2026) technique with challenge-specific parameters and inspect the result.

```python
sbox = [...]  # 256 entries
if len(set(sbox))  1:
            colliders = [i for i in range(256) if sbox[i] == val]
            delta = colliders[0] ^ colliders[1]
            print(f"S[{hex(colliders[0])}] = S[{hex(colliders[1])}] = {hex(val)}, delta = {hex(delta)}")
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/advanced-math.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/advanced-math.md#non-permutation-s-box-collision-attack-nullcon-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
