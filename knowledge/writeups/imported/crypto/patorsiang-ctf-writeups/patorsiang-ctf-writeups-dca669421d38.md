# Crypto Notes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-887AC1F088D57017`
> Repository: patorsiang/ctf-writeups
> Original path: notes/crypto.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/notes/crypto.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

Fill from drills — each new line must cite the drill that taught it. Identify whether data is encoded, encrypted, hashed, or compressed. Check common encodings first: hex, base64, URL encoding, ASCII, binary. Identify them by alphabet and length before opening a tool — see the table in general.md. Encoding has no key and is not a finding; decode it and keep going. For RSA, record n, e, ciphertexts, and any relationship between exponents or moduli. For oracle challenges, write down exactly what the service reveals and what input you control. Read the challenge description and title as a specification. Authors hide the mechanism in wordplay — "a story about *autos*" meant autokey.

## Concept

Fill from drills — each new line must cite the drill that taught it. Identify whether data is encoded, encrypted, hashed, or compressed. Check common encodings first: hex, base64, URL encoding, ASCII, binary. Identify them by alphabet and length before opening a tool — see the table in general.md. Encoding has no key and is not a finding; decode it and keep going. For RSA, record n, e, ciphertexts, and any relationship between exponents or moduli. For oracle challenges, write down exactly what the service reveals and what input you control. Read the challenge description and title as a specification. Authors hide the mechanism in wordplay — "a story about *autos*" meant autokey.

## Objective

Reproduce the documented solution for Crypto Notes and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Classical Ciphers: Triage Order
- Caesar / ROT13 — Read the Shift Off a Crib
- Autokey — the one worth memorising

## Tools

python, file

## Phases

### analysis: Classical Ciphers: Triage Order

Work down this list; each step cheaply eliminates a family. 1. Character set. Digits or +/= → encoding problem, not a cipher. 2. Structure preserved? If word lengths, spaces and punctuation survive, letters map to letters in place. Rules out transposition and block ciphers — you are in the substitution family. 3. Same word, same ciphertext? If a repeated plaintext word enciphers identically, it is monoalphabetic (Caesar, keyed substitution) → frequency analysis. If it differs by position, it is

```python
def ic(s):
    n = len(s)
    return sum(v * (v - 1) for v in Counter(s).values()) / (n * (n - 1))

def avg_column_ic(s, k):        # peak here => key length k
    return sum(ic(s[i::k]) for i in range(k)) / k
```

### analysis: Caesar / ROT13 — Read the Shift Off a Crib

The cheapest branch of step 3. If the cipher is monoalphabetic *and* the challenge format hands you a known prefix (CTF flags almost always do — <REDACTED_FLAG>'t guess the key and don't reach for frequency analysis on a 50-character string. Line the crib up and subtract: Confirm the *same* offset holds for every crib character. If it doesn't, that's the signal it isn't a Caesar at all — a real answer, arrived at in one step. Brute-forcing all 26 keys works too and costs nothing; the point

```python
shift = (ord(ct[0]) - ord(crib[0])) % 26   # verify across the whole crib
```

**Expected:** returns the input untouched.

### analysis: Autokey — the one worth memorising

key = PRIMER + plaintext, so ct[i] = pt[i] + pt[i - len(PRIMER)]. No period exists, so every classical periodicity attack fails by construction. But it is *weaker* than Vigenère against a known primer: each recovered letter becomes a key letter further along, so the whole message unravels from the primer alone. The attack is: find the primer, not break the key. A short primer is brute-forceable (26^5 is large, but n-gram scoring on the first ~40 letters prunes it instantly). Better, look for som

```python
def decrypt(ct, primer):
    pt = []
    for i, c in enumerate(ct):
        k = primer[i] if i < len(primer) else pt[i - len(primer)]
        pt.append(chr((ord(c) - ord(k)) % 26 + ord("a")))
    return "".join(pt)
```

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `notes/crypto.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/notes/crypto.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
