# rECp1cG Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6F2324B4A3C4E360`
> Repository: hax1ng/r3ctf-2026-writeups
> Original path: crypto/rECp1cG.md
> Source: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/crypto/rECp1cG.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

The challenge generates a random elliptic curve over a 1024-bit prime field: It also picks: a random starting point P0 a random step point G 21 consecutive points The service does not print the real x-coordinates. Instead it prints noisy versions: where each unknown error r_i is small-ish: The goal is to submit the exact P0.x. If we submit the right x-coordinate, the server gives us key_tag and ct; then we can recreate the encryption key and decrypt the flag. The timeout is 888 seconds, so the solve has to be automated and reasonably fast.

## Concept

The challenge generates a random elliptic curve over a 1024-bit prime field: It also picks: a random starting point P0 a random step point G 21 consecutive points The service does not print the real x-coordinates. Instead it prints noisy versions: where each unknown error r_i is small-ish: The goal is to submit the exact P0.x. If we submit the right x-coordinate, the server gives us key_tag and ct; then we can recreate the encryption key and decrypt the flag. The timeout is 888 seconds, so the solve has to be automated and reasonably fast.

## Objective

Reproduce the documented solution for rECp1cG Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- What the service does
- The important observation
- Turning modular equations into integer equations
- 2-adic beam search, in plain English

## Tools

python, sage

## Phases

### analysis: What the service does

The challenge generates a random elliptic curve over a 1024-bit prime field: It also picks: a random starting point P0 a random step point G 21 consecutive points The service does not print the real x-coordinates. Instead it prints noisy versions: where each unknown error r_i is small-ish: The goal is to submit the exact P0.x. If we submit the right x-coordinate, the server gives us key_tag and ct; then we can recreate the encryption key and decrypt the flag. The timeout is 888 seconds, so the s

**Expected:** E: y^2 = x^3 + a*x + b mod p
...
P_i = P0 + iG        for i = 0..20
...
states[i] = x(P_i) - r_i
...
|r_i| <= Delta
Delta = 2^451

### analysis: The important observation

For elliptic curves, if we know a point Q and have some unknown point P, there is a relation using only x-coordinates: This is very useful because the service gives us a bunch of consecutive points. I used the middle printed state, index 10, as the center: For each distance m = 1..10, the two neighboring points are: Since mG is known, the identity gives one modular polynomial equation for each symmetric pair. The unknowns are the hidden errors: So we get 10 equations in 11 small unknowns: The bo

**Expected:** (x(P+Q) + x(P-Q)) * (x(P) - x(Q))^2
=
2 * (x(P) + x(Q)) * (x(P)*x(Q) + a) + 4b       mod p
...
P_10
...
P_10+m = P_10 + mG
P_10-m = P_10 - mG
...
x  = r_10
 y_m = r_10+m + r_10-m
...
r_10, y_1, y_2, ..., y_10
...
|r_10| <= 2^451
|y_m| <= 2^452

### analysis: Turning modular equations into integer equations

At this point we have polynomial equations that are true modulo p, and the roots are small. This is exactly the kind of situation where Coppersmith-style lattice methods are useful. The implementation built an XHS22-style lattice from the 10 modular equations. The parameters that worked were: The lattice had size roughly: The rough process was: 1. Build the 10 polynomial equations from the elliptic-curve identity. 2. Generate shifted/multiplied versions of them modulo powers of p. 3. Scale every

```bash
flatter -rhf 1.08
```

**Expected:** center = 10
n      = 10
D      = 2
t      = 1
...
464 x 464

### analysis: 2-adic beam search, in plain English

Instead of immediately trying to solve all equations exactly, I solved them bit by bit modulo powers of two: Why powers of two? Because the hidden errors are just integers, and if we can recover enough low bits, we can lift the solution until it covers the full 451-bit bound. The solver used a beam search: 1. Try all 2^11 = 2048 possible parity patterns for the 11 unknowns. 2. Score each pattern by how many reduced polynomial rows it satisfies modulo 2. 3. Keep many promising states, not just th

**Expected:** mod 2
mod 4
mod 8
mod 16
...
...
level 3 top score: 150
level 4 top score: 142
level 5 top score: 141
level 6 top score: 140

### exploitation: Recovering `P0`

The 2-adic solve gives us the center error: So we recover the exact middle x-coordinate: An elliptic-curve x-coordinate has two possible y-coordinates. Since the prime was chosen as p % 4 == 3, square roots are easy: So we try both: For each candidate P_10, subtract 10G: Then validate by regenerating all 21 points and checking that each x-coordinate is within Delta of the printed states[i]. Only one sign passes.

```python
y = pow(rhs, (p + 1)//4, p)
```

**Expected:** r_10
...
x(P_10) = states[10] + r_10
...
(x, y)
(x, -y mod p)
...
P0 = P_10 - 10G

### flag_recovery: Decrypting the flag

Once the correct P0.x is submitted, the server prints: The challenge key is: Then the ciphertext is XORed with a SHA-256 stream generated from that key. Recreate the stream, XOR it with ct, and the flag pops out.

```python
material = a || b || G.x || G.y || P0.x || P0.y
key = sha256(material + b"|" + key_tag).digest()
```

**Expected:** # ok
key_tag = '...'
ct = '...'

### exploitation: Final solver flow

The final dynamic solver was solve_live_beamfast.py using beam_fast.py: 1. Connect to the service. 2. Parse p, a, b, Delta, G, states. 3. Build the XHS22 lattice. 4. Reduce it with flatter -rhf 1.08. 5. Reconstruct reduced polynomial rows. 6. Run the all-row 2-adic beam search. 7. If the instance is weak, abort and retry with a fresh instance. 8. If a stable branch appears, Hensel-lift it to 454 bits. 9. Recover P0 and submit P0.x. 10. Decrypt the returned ciphertext. Command used for the succes

```bash
HOST=challenge.ctf2026.r3kapig.com \
PORT=30592 \
OMP_NUM_THREADS=18 \
PATH=/home/haxor/rECp1cG_solve/bin:/home/haxor/ctfbin:$PATH \
LD_LIBRARY_PATH=/home/haxor/rECp1cG_solve/lib:/home/haxor/ctfbin:/home/haxor/miniforge3/envs/sage/lib \
BEAM_VALIDATE_MIN_TOP=50 \
BEAM_ABORT_MIN_TOP=40 \
python3 -u solve_live_beamfast.py
```

**Expected:** returned ciphertext.

## Lessons Learned

- This is an elliptic-curve hidden number problem with very large errors.
- The obvious small-known-fraction attack from the referenced paper is not enough
- Pairing points symmetrically around the middle gives clean x-only equations.
- A 464-dimensional Coppersmith-style lattice gives many useful polynomial rows.
- The practical trick was not just lattice reduction; it was selecting the right
- Since the challenge is dynamic, retrying weak instances is part of the solve.

## Source

- Repository: `hax1ng/r3ctf-2026-writeups`
- Path: `crypto/rECp1cG.md`
- Commit: `9fba9f3c4edbdf007c3b05ae0144795728fbf69e`
- URL: https://github.com/hax1ng/r3ctf-2026-writeups/blob/9fba9f3c4edbdf007c3b05ae0144795728fbf69e/crypto/rECp1cG.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
