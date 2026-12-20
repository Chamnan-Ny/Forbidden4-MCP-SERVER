# CTF Crypto - Modern Cipher Attacks (Part 3) - Custom Hash State Reversal via Known Intermediates (BackdoorCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6057C41C958D0139`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-3.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#custom-hash-state-reversal-via-known-intermediates-backdoorctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Collision Course): Custom hash processes 4-byte blocks, updating state with XOR and rotations. If intermediate states are printed, reverse each block's hash by computing hash(block) = s(i) XOR ROL(s(i+1), 7). Then brute-force 4-byte printable inputs matching each hash value.

## Concept

Apply the documented Custom Hash State Reversal via Known Intermediates (BackdoorCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Custom Hash State Reversal via Known Intermediates (BackdoorCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (Collision Course): Custom hash processes 4-byte blocks, updating state with XOR and rotations. If intermediate states are printed, reverse each block's hash by computing hash(bloc
- Custom Hash State Reversal via Known Intermediates (BackdoorCTF 2016)

## Tools

python

## Phases

### analysis: Recognize Custom Hash State Reversal via Known Intermediates (BackdoorCTF 2016)

(Collision Course): Custom hash processes 4-byte blocks, updating state with XOR and rotations. If intermediate states are printed, reverse each block's hash by computing hash(block) = s(i) XOR ROL(s(i+1), 7). Then brute-force 4-byte printable inputs matching each hash value.

### exploitation: Custom Hash State Reversal via Known Intermediates (BackdoorCTF 2016)

Apply the documented custom hash state reversal via known intermediates (backdoorctf 2016) technique with challenge-specific parameters and inspect the result.

```python
def reverse_hash_states(states):
    """Given intermediate hash states, recover per-block hash values."""
    blocks = []
    for i in range(len(states) - 1):
        # state_update: s(i+1) = ROR(s(i) ^ hash(block), 7)
        # Therefore:    hash(block) = s(i) ^ ROL(s(i+1), 7)
        h = states[i] ^ rol32(states[i+1], 7)
        blocks.append(h)
    return blocks

def rol32(val, n):
    return ((val > (32 - n))) & 0xFFFFFFFF

# Brute-force printable 4-byte blocks matching each hash
import itertools, string
for target_hash in block_hashes:
    for chars in itertools.product(string.printable, repeat=4):
        block = bytes(ord(c) for c in chars)
        if custom_hash(block) == target_hash:
            print(f"Found: {block}")
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-3.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-3.md#custom-hash-state-reversal-via-known-intermediates-backdoorctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
