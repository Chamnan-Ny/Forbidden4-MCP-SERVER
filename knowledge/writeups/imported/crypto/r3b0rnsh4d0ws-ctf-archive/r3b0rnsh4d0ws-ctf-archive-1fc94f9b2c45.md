# Merkle's Trapdoor — Kali Team CTF 26 (Crypto, 100)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6910A232C5CF6C7F`
> Repository: r3b0rnsh4d0ws/ctf-archive
> Original path: writeups/KaliTeam-CTF-26/Crypto/kali_team_merkles_trapdoor.md
> Source: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/KaliTeam-CTF-26/Crypto/kali_team_merkles_trapdoor.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Archive
**Difficulty:** 

## Description

100 PTS, 385 solves. Author F4R3S. "Behind every great knapsack lies a hidden trapdoor. Can you find your way through the super-increasing shadows?" Given: ciphertext hex 1b99090e0a6109e30414099a090e0a6f211704f4060a20341b99058c060a1c2809d51cbd0a6104e60a6f1cbd21921c281b9921921cbd090320421cbd203f1b990a72 and public key {14, 5937, 140, 213, 3, 1403, 901, 2009}.

## Concept

100 PTS, 385 solves. Author F4R3S. "Behind every great knapsack lies a hidden trapdoor. Can you find your way through the super-increasing shadows?" Given: ciphertext hex 1b99090e0a6109e30414099a090e0a6f211704f4060a20341b99058c060a1c2809d51cbd0a6104e60a6f1cbd21921c281b9921921cbd090320421cbd203f1b990a72 and public key {14, 5937, 140, 213, 3, 1403, 901, 2009}.

## Objective

Reproduce the documented solution for Merkle's Trapdoor — Kali Team CTF 26 (Crypto, 100) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution

## Tools

python

## Phases

### exploitation: Solution

Merkle-Hellman knapsack. 8-element public key → each block of 4 hex digits is one byte (subset sum). Precompute all 2^8 subset sums, map sum→mask, decode each block with bit i = pubkey element i.

```python
blocks = [int(ct[i:i+4], 16) for i in range(0, len(ct), 4)]
mask_to_sum = {}
for mask in range(1 << len(pubkey)):
    mask_to_sum[sum(a for i, a in enumerate(pubkey) if mask & (1 << i))] = mask
print("".join(chr(mask_to_sum[b]) for b in blocks))
```

## Lessons Learned

- Small public key ⇒ exhaustive subset-sum, no trapdoor recovery needed.
- Block count = flag length; block size = encoding unit.
- Technique: research/crypto/merkle_hellman_small_public_key.md

## Source

- Repository: `r3b0rnsh4d0ws/ctf-archive`
- Path: `writeups/KaliTeam-CTF-26/Crypto/kali_team_merkles_trapdoor.md`
- Commit: `554b7511a5aaaa12143fbda0dd6c65a093ca81ad`
- URL: https://github.com/r3b0rnsh4d0ws/ctf-archive/blob/554b7511a5aaaa12143fbda0dd6c65a093ca81ad/writeups/KaliTeam-CTF-26/Crypto/kali_team_merkles_trapdoor.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
