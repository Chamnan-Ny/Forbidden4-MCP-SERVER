# Hackel

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-542395F1ECC539E0`
> Repository: amirali-cheraghi-cyber/olympics-ctf-2026-writeups
> Original path: challenges/Hackel/README.md
> Source: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/Hackel/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Hackel is a cryptographic challenge based on algebraic group presentations. The service exposes a set of training samples and encrypted words, together with a homomorphic concatenation oracle and several ways of attempting to unlock the vault. The challenge claims that the underlying representation has an enormous search space. However, the provided training data leaks enough information to recover a much simpler representation.

## Concept

Hackel is a cryptographic challenge based on algebraic group presentations. The service exposes a set of training samples and encrypted words, together with a homomorphic concatenation oracle and several ways of attempting to unlock the vault. The challenge claims that the underlying representation has an enormous search space. However, the provided training data leaks enough information to recover a much simpler representation.

## Objective

Reproduce the documented solution for Hackel and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Analyzing the Training Data
- Recovering the Encoding
- Recovering the Encrypted Data

## Tools

netcat, python

## Phases

### enumeration: Enumeration

Connecting to the service: The service provides the following options: The most interesting option is: which returns:

```bash
nc {target_ip} 3771
```

**Expected:** [1] View Public Parameters & Relations
[2] View Training Samples & Encrypted Flag Words
[3] Homomorphic Word Concatenation Oracle
[4] Submit Recovered Equivalent Key (Unlock Flag)
[5] Interactive Speed Challenge (Unlock Flag)
[6] Exit
...
2] View Training Samples & Encrypted Flag Words
...
Zero Training Words (16)
One Training Words (16)
Encrypted Flag Words (496)

### analysis: Analyzing the Training Data

The zero-training samples consist only of a characters: All of these evaluate to the identity element. This indicates that a contributes no information to the resulting representation. Therefore: The one-training samples, on the other hand, contain b: These evaluate to the non-zero element. This gives the important relation: The exact number of a characters is irrelevant.

**Expected:** a
aa
aaaa
aaaaaa
aaaaaaa
aaaaaaaa
aaaaaaaaa
...
...
a → 0
...
b
ab
aab
aaaab
aaaaaab
...
...
b → 1

### exploitation: Recovering the Encoding

The training samples reveal that the representation is effectively binary. Only the parity of the number of b characters matters: Therefore: For example: The homomorphic concatenation behavior is consistent with this representation, since combining two words corresponds to combining their underlying binary values. The supposedly huge search space is therefore unnecessary to explore.

```python
value = word.count("b") % 2
```

**Expected:** even number of b → 0
odd number of b  → 1
...
aaaaaa → 0
aaaa   → 0
aab    → 1
aaaaab → 1
b      → 1

### exploitation: Recovering the Encrypted Data

The service provides 496 encrypted words. Since each word represents one bit: and: we can process the encrypted words eight at a time. For each group of eight words, the recovered bits are assembled into one byte: The resulting plaintext begins with the expected CTF format: confirming that the recovered representation is correct.

```python
def decode_word(word):
    return word.count("b") % 2

flag_bytes = []

for i in range(0, len(encrypted), 8):
    byte = 0

    for j in range(8):
        bit = decode_word(encrypted[i + j])
        byte = (byte << 1) | bit

    flag_bytes.append(byte)

flag = ''.join(chr(b) for b in flag_bytes)

print(flag)
```

**Expected:** 496 bits
...
496 / 8 = 62 bytes
...
<REDACTED_FLAG>

### exploitation: Solve

The complete attack can be summarized as: The key insight is that the advertised large algebraic search space can be bypassed entirely by recovering the leaked representation from the training samples.

**Expected:** Training Samples
       ↓
a → Identity
       ↓
b → Non-zero element
       ↓
Parity of b determines the value
       ↓
count(b) % 2
       ↓
496 encrypted words
       ↓
496 bits
       ↓
8 bits → 1 byte
       ↓
ASCII
       ↓
Flag

## Source

- Repository: `amirali-cheraghi-cyber/olympics-ctf-2026-writeups`
- Path: `challenges/Hackel/README.md`
- Commit: `891f27238701e2a460b4b94721129c6266120924`
- URL: https://github.com/amirali-cheraghi-cyber/olympics-ctf-2026-writeups/blob/891f27238701e2a460b4b94721129c6266120924/challenges/Hackel/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
