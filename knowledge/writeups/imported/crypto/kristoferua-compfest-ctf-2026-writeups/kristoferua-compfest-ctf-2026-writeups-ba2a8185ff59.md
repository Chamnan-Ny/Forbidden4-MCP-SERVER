# piyakcrypt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A023B3A59D4AA46E`
> Repository: kristoferUA/COMPFEST-CTF-2026-writeups
> Original path: COMPFEST18-piyakcrypt-writeup/README.md
> Source: https://github.com/kristoferUA/COMPFEST-CTF-2026-writeups/blob/6bc274fb4c306748a7500b39713e5304ea8d579e/COMPFEST18-piyakcrypt-writeup/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The important part of chall.py is the private key generation: Every unit has a different random middle piece, but the top and bottom 20 bits are shared and can be printed from the damaged record. The signature code is normal ECDSA: but the nonce is biased: So the high 128 bits of k come from Python random, while the low 128 bits stay unknown.

## Concept

The important part of chall.py is the private key generation: Every unit has a different random middle piece, but the top and bottom 20 bits are shared and can be printed from the damaged record. The signature code is normal ECDSA: but the nonce is biased: So the high 128 bits of k come from Python random, while the low 128 bits stay unknown.

## Objective

Reproduce the documented solution for piyakcrypt and recover the flag.

## Prerequisites

- Install: python -m pip install -r requirements.txt

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Challenge summary
- Challenge summary (command 2)
- Challenge summary (command 3)
- What the data panel leaks

## Tools

netcat, python

## Phases

### analysis: Challenge summary

The important part of chall.py is the private key generation: Every unit has a different random middle piece, but the top and bottom 20 bits are shared and can be printed from the damaged record. The signature code is normal ECDSA: but the nonce is biased: So the high 128 bits of k come from Python random, while the low 128 bits stay unknown.

```python
tag_high = random.getrandbits(20)
tag_low = random.getrandbits(20)
_ = [random.getrandbits(32) for _ in range(622)]

piece = int.from_bytes(os.urandom(D_BYTES), "big")
secret = <REDACTED_SECRET> << 236) | (piece << 20) | tag_low
```

### analysis: Challenge summary (command 2)

The important part of chall.py is the private key generation: Every unit has a different random middle piece, but the top and bottom 20 bits are shared and can be printed from the damaged record. The signature code is normal ECDSA: but the nonce is biased: So the high 128 bits of k come from Python random, while the low 128 bits stay unknown.

```python
s = inverse(k) * (z + r * secret) mod n
```

### analysis: Challenge summary (command 3)

The important part of chall.py is the private key generation: Every unit has a different random middle piece, but the top and bottom 20 bits are shared and can be printed from the damaged record. The signature code is normal ECDSA: but the nonce is biased: So the high 128 bits of k come from Python random, while the low 128 bits stay unknown.

```python
chunk_a = make_piece(random.getrandbits(64), random.getrandbits(64), total_signatures)
chunk_b = int.from_bytes(os.urandom(16), "big")
k = (chunk_a << 128) | chunk_b
```

### analysis: What the data panel leaks

The data panel prints 32-bit PRNG outputs after applying an invertible transform: panel_value only uses xor, rotate, and addition modulo 2^32, so it can be reversed. The first two PRNG outputs are partially leaked as tag_high and tag_low, then the challenge skips 622 more 32-bit outputs. That means exactly 624 MT19937 outputs are consumed before the data panel starts. By reading the data panel 8 times, we get: full 32-bit outputs. After reversing panel_value and untempering those values, we can

```python
entry = panel_value(random.getrandbits(32), pos)
```

**Expected:** 8 * 78 = 624

### analysis: Turning signatures into HNP

For one unit, request 4 signatures. Since we know the MT state, we know the high part of each nonce: where K_i is known and u_i < 2^128 is unknown. The private key has the form: where p < 2^216 is the unknown middle piece. From ECDSA: Substituting both forms gives: This is a small Hidden Number Problem instance. There are 4 equations, one shared unknown p, and four bounded nonce tails u_i. A short CVP/LLL lattice recovers p, then the full private key d.

**Expected:** k_i = K_i * 2^128 + u_i
...
d = known_high_low + p * 2^20
...
s_i * k_i = z_i + r_i * d mod n
...
r_i * 2^20 * p - s_i * u_i =
s_i * K_i * 2^128 - z_i - r_i * known_high_low mod n

### exploitation: Final solver behavior

The solver: 1. Connects to the service and reads record_high and record_low. 2. Reads the data panel 8 times. 3. Reverses panel_value and reconstructs MT19937. 4. Requests 4 signatures from unit 0. 5. Predicts the high 128 bits of each nonce. 6. Solves the HNP with LLL/CVP. 7. Submits the recovered private key as the integer code. The successful run ended with:

**Expected:** <REDACTED_FLAG>

### analysis: Running it

Python 3.10 or newer is recommended. The host and port can be overridden: For a local check against the provided challenge files: That local run prints the fake flag from the attachment, which is useful for testing the exploit before attacking the remote service.

```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python solve.py
```

### analysis: Running it (command 2)

Python 3.10 or newer is recommended. The host and port can be overridden: For a local check against the provided challenge files: That local run prints the fake flag from the attachment, which is useful for testing the exploit before attacking the remote service.

```bash
python solve.py --host {target_ip} --port 3002
```

### analysis: Running it (command 3)

Python 3.10 or newer is recommended. The host and port can be overridden: For a local check against the provided challenge files: That local run prints the fake flag from the attachment, which is useful for testing the exploit before attacking the remote service.

```bash
python solve.py local
```

## Source

- Repository: `kristoferUA/COMPFEST-CTF-2026-writeups`
- Path: `COMPFEST18-piyakcrypt-writeup/README.md`
- Commit: `6bc274fb4c306748a7500b39713e5304ea8d579e`
- URL: https://github.com/kristoferUA/COMPFEST-CTF-2026-writeups/blob/6bc274fb4c306748a7500b39713e5304ea8d579e/COMPFEST18-piyakcrypt-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
