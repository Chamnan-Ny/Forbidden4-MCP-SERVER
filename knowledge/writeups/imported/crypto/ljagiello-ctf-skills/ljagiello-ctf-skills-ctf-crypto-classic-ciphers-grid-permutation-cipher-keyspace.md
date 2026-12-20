# CTF Crypto - Classic Ciphers - Grid Permutation Cipher Keyspace Reduction (BSidesSF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8071CD0D3CB5693B`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#grid-permutation-cipher-keyspace-reduction-bsidessf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(ghostcrypt): A substitution cipher built on a 5x5 grid where the key permutes rows and columns independently. Row permutations and column permutations commute — applying all row swaps then all column swaps gives the same result regardless of order. This collapses the keyspace from potentially huge to just 5! x 5! = 14,400 combinations, making brute-force trivial.

## Concept

Apply the documented Grid Permutation Cipher Keyspace Reduction (BSidesSF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented Grid Permutation Cipher Keyspace Reduction (BSidesSF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (ghostcrypt): A substitution cipher built on a 5x5 grid where the key permutes rows and columns independently. Row permutations and column permutations commute — applying all row s
- Grid Permutation Cipher Keyspace Reduction (BSidesSF 2026)

## Tools

python

## Phases

### analysis: Recognize Grid Permutation Cipher Keyspace Reduction (BSidesSF 2026)

(ghostcrypt): A substitution cipher built on a 5x5 grid where the key permutes rows and columns independently. Row permutations and column permutations commute — applying all row swaps then all column swaps gives the same result regardless of order. This collapses the keyspace from potentially huge to just 5! x 5! = 14,400 combinations, making brute-force trivial.

### exploitation: Grid Permutation Cipher Keyspace Reduction (BSidesSF 2026)

Apply the documented grid permutation cipher keyspace reduction (bsidessf 2026) technique with challenge-specific parameters and inspect the result.

```python
from itertools import permutations

# 5x5 grid substitution cipher — brute force row+column permutations
grid_size = 5
ciphertext = "..."  # encrypted text
wordlist = set(open("/usr/share/dict/words").read().split())

for row_perm in permutations(range(grid_size)):
    for col_perm in permutations(range(grid_size)):
        # Apply inverse permutation to grid
        decrypted = apply_grid_permutation(ciphertext, row_perm, col_perm)
        words = decrypted.split()
        if sum(1 for w in words if w.lower() in wordlist) > len(words) * 0.5:
            print(f"Key: rows={row_perm}, cols={col_perm}")
            print(decrypted)
            break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#grid-permutation-cipher-keyspace-reduction-bsidessf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
