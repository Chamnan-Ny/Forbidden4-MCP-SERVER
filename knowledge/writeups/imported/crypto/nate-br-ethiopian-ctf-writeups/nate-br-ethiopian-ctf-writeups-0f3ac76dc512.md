# Imperial Scout Reconnaissance — Landmark Cipher

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-63657C2DF2C9F780`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: ADWA CTF/crypto/Imperial Scout Reconnaissance — Landmark Cipher.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/crypto/Imperial%20Scout%20Reconnaissance%20—%20Landmark%20Cipher.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** ADWA CTF
**Difficulty:** 

## Description

The challenge provides a reconnaissance dispatch text file (recon_dispatch.txt) containing intelligence from Ras Alula Engida and Fitawrari Gebeyehu on the night before the Battle of Adwa. Key excerpts from the dispatch: Observation Redoubt: Twin-peaked basalt mountain at 2,434 m elevation, coordinates 14.1750° N, 38.8917° E. Historical Name: Mount Soloda (SOLODA). Enciphered Runner Wire: <REDACTED_FLAG><REDACTED_FLAG> (length 65) Cipher Key: Landmark name in uppercase (SOLODA). Integrity Checksum (SHA-256): fdc5387f7f3856372555348f0160fef3d738d5e20b10c9cdff58502c9e490105

## Concept

The challenge provides a reconnaissance dispatch text file (recon_dispatch.txt) containing intelligence from Ras Alula Engida and Fitawrari Gebeyehu on the night before the Battle of Adwa. Key excerpts from the dispatch: Observation Redoubt: Twin-peaked basalt mountain at 2,434 m elevation, coordinates 14.1750° N, 38.8917° E. Historical Name: Mount Soloda (SOLODA). Enciphered Runner Wire: <REDACTED_FLAG><REDACTED_FLAG> (length 65) Cipher Key: Landmark name in uppercase (SOLODA). Integrity Checksum (SHA-256): fdc5387f7f3856372555348f0160fef3d738d5e20b10c9cdff58502c9e490105

## Objective

Reproduce the documented solution for Imperial Scout Reconnaissance — Landmark Cipher and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Landmark & Key Identification
- 2. Cipher Structure & Mechanics
- Solver Script

## Tools

python, file

## Phases

### analysis: 1. Landmark & Key Identification

The dispatch explicitly links the scout vantage point to Mount Soloda overlooking Adwa: The encryption key is established as:

**Expected:** TERRAIN INTELLIGENCE & OBSERVATION POST IDENTIFICATION:
- Elevation: 2,434 meters above sea level
- Coordinates: 14.1750° N, 38.8917° E
- Geography: Twin-peaked basalt mountain rising abruptly from the high plateau
- Historical Name: Mount Soloda (Primary Landmark Key: SOLODA)
...
KEY = "SOLODA"

### analysis: 2. Cipher Structure & Mechanics

The dispatch defines the alphabet: A–Z: indices 0–25 (26 characters) a–z: indices 26–51 (26 characters) 0–9: indices 52–61 (10 characters) _: index 62 {: index 63 }: index 64 The ciphertext string contains dashes (-) at indices 14 and 17:

**Expected:** ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_{}"
...
<REDACTED_FLAG>bGCFq_7HD{EC

### exploitation: Solver Script

Running the script recovers the flag and confirms an exact match with the SHA-256 integrity checksum.

```python
import hashlib

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_{}"
wire = "<REDACTED_FLAG>bGCFq_7HD{EC"
key = "SOLODA"
expected_sha = "fdc5387f7f3856372555348f0160fef3d738d5e20b10c9cdff58502c9e490105"

N = len(alphabet)
plaintext = []

for i, ch in enumerate(wire):
    if ch in alphabet:
        k_ch = key[i % len(key)]
        c_val = alphabet.index(ch)
        k_val = alphabet.index(k_ch)
        p_val = (c_val - k_val) % N
        plaintext.append(alphabet[p_val])
    else:
        plaintext.append(ch)

recovered = "".join(plaintext)
calc_sha = hashlib.sha256(recovered.encode()).hexdigest()

assert calc_sha == expected_sha
print(f"Decrypted flag: [REDACTED]")
print(f"Checksum matched: {calc_sha == expected_sha}")
```

## Lessons Learned

- Classical polyalphabetic ciphers (Vigenère) can be generalized to non-standard alphabets incorporating alphanumeric characters and bracket symbols.
- Key index stream alignment across delimiters (such as hyphens) is crucial: testing whether the key counter advances on non-alphabet characters quickly isolates the correct stream phase.
- Provided SHA-256 checksums serve as authoritative validation vectors during automated cryptanalysis.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `ADWA CTF/crypto/Imperial Scout Reconnaissance — Landmark Cipher.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/ADWA%20CTF/crypto/Imperial%20Scout%20Reconnaissance%20—%20Landmark%20Cipher.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
