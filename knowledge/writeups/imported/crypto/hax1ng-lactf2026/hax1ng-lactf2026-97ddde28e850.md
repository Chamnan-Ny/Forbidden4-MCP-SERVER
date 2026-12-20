# Lazy Bigrams Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C86730A82941CF23`
> Repository: hax1ng/LACTF2026
> Original path: crypto/lazy_bigrams/README.md
> Source: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/crypto/lazy_bigrams/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** LACTF 2026
**Difficulty:** 

## Description

Don't feel like writing a plaintext... Flag is all lowercase. flag format lactf{...} We're given two files: chall.py - the encryption script ct.txt - the ciphertext (2158 characters of uppercase letters)

## Concept

Don't feel like writing a plaintext... Flag is all lowercase. flag format lactf{...} We're given two files: chall.py - the encryption script ct.txt - the ciphertext (2158 characters of uppercase letters)

## Objective

Reproduce the documented solution for Lazy Bigrams Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1: Double Phonetic Encoding
- Step 2: Bigram Substitution Cipher
- Key Insight #1: We Know the Prefix!
- The Result

## Tools

python

## Phases

### analysis: Step 1: Double Phonetic Encoding

The flag gets encoded using the NATO phonetic alphabet... twice. So if the flag is lactf{hi}: 1. First encoding: L → LIMA, A → ALPHA, etc. Result: LIMAALPHACHARLIETANGOFOXTROTOPENCURLYBRACEHOTTELINDIASLOSECURLYBRACE 2. Second encoding: Each letter of THAT gets encoded L → LIMA, I → INDIA, M → MIKE, A → ALPHA... Result: A really long string of phonetic words Also, if the result has odd length, an X is appended for padding.

```python
phonetic_map = {"A":"ALPHA", "B":"BRAVO", "C":"CHARLIE", ...}

pt = phonetic_mapping(phonetic_mapping(flag))
```

### analysis: Step 2: Bigram Substitution Cipher

After double encoding, the plaintext is encrypted with a bigram substitution cipher: This creates a random mapping where every pair of letters (bigram) gets swapped with another pair. For example: LI might become RX MA might become EN etc. There are 676 possible bigrams (26 × 26), and they're all randomly shuffled.

```python
bigrams = [chr(65+i//26)+chr(65+i%26) for i in range(26**2)]  # AA, AB, AC, ... ZZ
sub_bigrams = random.sample(bigrams, len(bigrams))  # Randomly shuffle them
```

### analysis: Key Insight #1: We Know the Prefix!

The flag starts with <REDACTED_FLAG>

```python
prefix = phonetic_mapping(phonetic_mapping("<REDACTED_FLAG>"))
# Result: 215 characters (216 with padding X)
```

**Expected:** gives us the first 215 characters of plaintext! Since the cipher works on bigrams (pairs), we can extract mappings for positions 0-213 (107 bigrams).

### analysis: The Result

The backtracking finds the flag almost instantly: Which decodes to leetspeak: "not really a bigram substitution but i will take it for now" A cheeky message from the challenge author! 😄

**Expected:** N0T_R34LLY_4_B1GR4M_SU8ST1TU7ION_BU7_1_W1LL_TAK3_1T_F0R_N0W

## Lessons Learned

- Known plaintext attacks are powerful - just knowing <REDACTED_FLAG>
- Structure constrains solutions - the double phonetic encoding meant very few valid plaintexts exist 3.
- Boundary conditions matter - the odd-length prefix created a tricky alignment issue 4.
- Backtracking + constraint propagation - a classic combo for solving constrained search problems

## Source

- Repository: `hax1ng/LACTF2026`
- Path: `crypto/lazy_bigrams/README.md`
- Commit: `53a87adf323c6e03326965f13b4286ea2867df82`
- URL: https://github.com/hax1ng/LACTF2026/blob/53a87adf323c6e03326965f13b4286ea2867df82/crypto/lazy_bigrams/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
