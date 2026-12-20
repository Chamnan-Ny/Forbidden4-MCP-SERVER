# CTF Crypto - Classic Ciphers - Variable-Length Homophonic Substitution (ASIS CTF Finals 2013)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-49CFF2B98E030165`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/classic-ciphers.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#variable-length-homophonic-substitution-asis-ctf-finals-2013
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Rookie Agent): Ciphertext uses alphanumeric characters grouped in blocks of 5. Single-character frequency analysis shows non-uniform distribution. N-gram analysis reveals repeated multi-character groups mapping to single plaintext characters, with different plaintext characters encoded by groups of different lengths (1-4 characters).

## Concept

Apply the documented Variable-Length Homophonic Substitution (ASIS CTF Finals 2013) technique when a challenge shows the same pattern.

## Objective

Apply the documented Variable-Length Homophonic Substitution (ASIS CTF Finals 2013) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 3/3 snippets parsed; none executed.

## Indicators

- (Rookie Agent): Ciphertext uses alphanumeric characters grouped in blocks of 5. Single-character frequency analysis shows non-uniform distribution. N-gram analysis reveals repeated
- Variable-Length Homophonic Substitution (ASIS CTF Finals 2013)

## Tools

python

## Phases

### analysis: Recognize Variable-Length Homophonic Substitution (ASIS CTF Finals 2013)

(Rookie Agent): Ciphertext uses alphanumeric characters grouped in blocks of 5. Single-character frequency analysis shows non-uniform distribution. N-gram analysis reveals repeated multi-character groups mapping to single plaintext characters, with different plaintext characters encoded by groups of different lengths (1-4 characters).

### exploitation: Variable-Length Homophonic Substitution (ASIS CTF Finals 2013)

Apply the documented variable-length homophonic substitution (asis ctf finals 2013) technique with challenge-specific parameters and inspect the result.

```python
from collections import Counter

ct = "6di16ovhtmnzslsxqcjo8fkdmtyrbn..."  # cleaned ciphertext
for n in range(1, 7):
    ngrams = [ct[i:i+n] for i in range(len(ct)-n+1)]
    freq = Counter(ngrams).most_common(20)
    print(f"{n}-grams: {freq[:10]}")
```

### analysis: Variable-Length Homophonic Substitution (ASIS CTF Finals 2013) (implementation 2)

Apply the documented variable-length homophonic substitution (asis ctf finals 2013) technique with challenge-specific parameters and inspect the result.

```python
# Iteratively replace most-frequent fixed groups with single symbols
substitutions = {
    '8fkd': 'E', '4bg9': 'I', 'lsxq': 'A', 'fmrk': 'B',
    '9gle': 'C', 'mtyr': 'D', 'cjo': 'F', 'htm': 'G',
    # ... continue for all identified groups
}
reduced = ct
for pattern, symbol in sorted(substitutions.items(), key=lambda x: -len(x[0])):
    reduced = reduced.replace(pattern, symbol)
```

### analysis: Variable-Length Homophonic Substitution (ASIS CTF Finals 2013) (implementation 3)

Apply the documented variable-length homophonic substitution (asis ctf finals 2013) technique with challenge-specific parameters and inspect the result.

```python
from itertools import permutations
from hashlib import sha256

partial_flag = '3c6a1c371b381c943065864b95ae5546'
ambiguous_chars = '12456789x'  # chars with uncertain mapping
known_hash = '9f2a579716af14400c9ba1de8682ca52c17b3ed4235ea17ac12ae78ca24876ef'

for p in permutations(ambiguous_chars):
    mapping = dict(zip(ambiguous_chars, p))
    candidate = ''.join(mapping.get(c, c) for c in partial_flag)
    if sha256(('ASIS_' + candidate).encode()).hexdigest() == known_hash:
        print(f"Flag: ")
        break
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/classic-ciphers.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/classic-ciphers.md#variable-length-homophonic-substitution-asis-ctf-finals-2013

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
