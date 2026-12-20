# Sultan

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2253A8D5A7A7226`
> Repository: hax1ng/ASIS-CTF-Quals-2026
> Original path: crypto/sultan/README.md
> Source: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/crypto/sultan/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

An encrypted archive from the sultan's laboratory has resurfaced. It is said to contain a message meant for the court alone. We get the source of a custom cryptosystem plus a web service. The service mints a random 28–32 character secret for our session, encrypts it, and serves a secret.enc. If we decrypt the secret and submit it before the 20-minute session expires, we get the flag. Challenge source is in src/ (app.py, crypto_engine.py); a captured sample is secret.enc.

## Concept

Reproduce the documented solution for Sultan and recover the flag.

## Objective

Reproduce the documented solution for Sultan and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/6 snippets parsed; none executed.

## Indicators

- Initial Analysis
- Initial Analysis (command 2)
- Vulnerability / Core Concept
- Vulnerability / Core Concept (command 2)

## Tools

curl, python, file, z3

## Phases

### analysis: Initial Analysis

Parameters (crypto_engine.py): The encryption key is a 64-coefficient vector s with every coefficient in {-3,…,3}. The stream key and a keyed BLAKE2s tag are derived from it: The BLAKE2s tag lets us confirm with certainty when the correct s is found. The only hard part is recovering the 64 tiny coefficients. Each secret.enc contains 70 transcripts built from the same key. Note: hitting /download again mints a fresh temporary key s (the plaintext secret stays the same), so transcripts from differ

```python
q = 8380417
n = 64
m = 70
b = 65000
secret_bound = 3
```

### analysis: Initial Analysis (command 2)

Parameters (crypto_engine.py): The encryption key is a 64-coefficient vector s with every coefficient in {-3,…,3}. The stream key and a keyed BLAKE2s tag are derived from it: The BLAKE2s tag lets us confirm with certainty when the correct s is found. The only hard part is recovering the 64 tiny coefficients. Each secret.enc contains 70 transcripts built from the same key. Note: hitting /download again mints a fresh temporary key s (the plaintext secret stays the same), so transcripts from differ

```python
w = struct.pack("<" + "b"*64, *s)
k = SHAKE256(b"SULTAN/key" + w, 32)
pad = SHAKE256(b"SULTAN/stream" + k + nonce, len(secret))
ciphertext = secret XOR pad
```

### analysis: Vulnerability / Core Concept

The file leaks 70 approximate linear equations about a very small secret key. For each transcript the server draws a random vector u, derives public vectors c, r from a seed, and publishes v = u + c*s (negacyclic mult, mod q) plus a *rounded* inner product: We only get h, not the exact inner product, but h pins to a 65000-wide interval: Using u = v - c*s and taking the inner product with r: Define B = mod q and let A be the 64-length row giving = A·s (both r and c are public, so A is computable

```python
h = ( mod q) // 65000
```

### analysis: Vulnerability / Core Concept (command 2)

The file leaks 70 approximate linear equations about a very small secret key. For each transcript the server draws a random vector u, derives public vectors c, r from a seed, and publishes v = u + c*s (negacyclic mult, mod q) plus a *rounded* inner product: We only get h, not the exact inner product, but h pins to a 65000-wide interval: Using u = v - c*s and taking the inner product with r: Define B = mod q and let A be the 64-length row giving = A·s (both r and c are public, so A is computable

Documented artifact:
65000·h   mod q)  <  65000·(h+1)

### analysis: Vulnerability / Core Concept (command 3)

The file leaks 70 approximate linear equations about a very small secret key. For each transcript the server draws a random vector u, derives public vectors c, r from a seed, and publishes v = u + c*s (negacyclic mult, mod q) plus a *rounded* inner product: We only get h, not the exact inner product, but h pins to a 65000-wide interval: Using u = v - c*s and taking the inner product with r: Define B = mod q and let A be the 64-length row giving = A·s (both r and c are public, so A is computable

Documented artifact:
 =  -    (mod q)

### exploitation: Exploitation

The solver is solve.py. It parses the 70 transcripts, builds the 70×64 matrix A and vectors B, leak, then solves via a Kannan embedding lattice: with W = 9000 scaling the small secret to the interval-error size, M = 20000 the embedding constant, and centered targets y_i = (B_i - 65000·h_i - 32500) mod q. Dimension is 64 + 70 + 1 = 135. A short combination row equals (W·s, A·s + q·z - y, -M): Candidate rows are filtered by three checks that make false positives impossible: 1. all 64 coefficients

```python
LLL.reduction(L, delta=0.99, eta=0.501)
BKZ.reduction(L, BKZ.Param(block_size=18, max_loops=3))
BKZ.reduction(L, BKZ.Param(block_size=24, max_loops=3))
```

**Expected:** [ W·I_64      A^T       0 ]
[   0       q·I_70      0 ]
[   0          y        M ]
...
[*] Parsed 70 transcripts, ciphertext length=30
[*] LLL: dimension=135, weight=9000, embed=20000
[+] secret =

### exploitation: Exploitation (command 2)

The solver is solve.py. It parses the 70 transcripts, builds the 70×64 matrix A and vectors B, leak, then solves via a Kannan embedding lattice: with W = 9000 scaling the small secret to the interval-error size, M = 20000 the embedding constant, and centered targets y_i = (B_i - 65000·h_i - 32500) mod q. Dimension is 64 + 70 + 1 = 135. A short combination row equals (W·s, A·s + q·z - y, -M): Candidate rows are filtered by three checks that make false positives impossible: 1. all 64 coefficients

```python
w = struct.pack("<" + "b"*64, *recovered_s)
k = shake_256(b"SULTAN/key" + w).digest(32)
pad = shake_256(b"SULTAN/stream" + k + nonce).digest(len(ct))
plaintext = bytes(a ^ b for a, b in zip(ct, pad))
```

**Expected:** [ W·I_64      A^T       0 ]
[   0       q·I_70      0 ]
[   0          y        M ]
...
[*] Parsed 70 transcripts, ciphertext length=30
[*] LLL: dimension=135, weight=9000, embed=20000
[+] secret =

### exploitation: Exploitation (command 3)

The solver is solve.py. It parses the 70 transcripts, builds the 70×64 matrix A and vectors B, leak, then solves via a Kannan embedding lattice: with W = 9000 scaling the small secret to the interval-error size, M = 20000 the embedding constant, and centered targets y_i = (B_i - 65000·h_i - 32500) mod q. Dimension is 64 + 70 + 1 = 135. A short combination row equals (W·s, A·s + q·z - y, -M): Candidate rows are filtered by three checks that make false positives impossible: 1. all 64 coefficients

```bash
curl -sS -b cookies.txt -H 'Content-Type: application/json' \
    --data '{"guess":"91k1CcxnIb5O5bnYafYHG1lGTwvekV"}' "$URL/api/verify"
# {"success": true, "flag": ""}
```

**Expected:** [ W·I_64      A^T       0 ]
[   0       q·I_70      0 ]
[   0          y        M ]
...
[*] Parsed 70 transcripts, ciphertext length=30
[*] LLL: dimension=135, weight=9000, embed=20000
[+] secret =

## Lessons Learned

- Rounding a secret-dependent value does not make it safe to publish: each transcript
- LLL/BKZ excel at combining many pieces of partial linear information (here via a Kannan
- The very smallness that made s look "secure" is exactly what makes the target lattice

## Source

- Repository: `hax1ng/ASIS-CTF-Quals-2026`
- Path: `crypto/sultan/README.md`
- Commit: `6fbef758995349449251592772d5605ed40b7da5`
- URL: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/crypto/sultan/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
