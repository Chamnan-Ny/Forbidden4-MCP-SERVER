# Vault Cipher — HackCTF Crypto Challenge Write-up

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-055BCEF540C13701`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Vault_Cipher_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Vault_Cipher_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

Target: capture.bin + leaked cipher.py Category: Crypto Vulnerability: Homemade stream cipher — raw 64-bit LCG state XORed into plaintext, broken with known plaintext Flag: <REDACTED_FLAG> Status: Solved Date: 2026-10-25

## Concept

Reproduce the documented solution for Vault Cipher — HackCTF Crypto Challenge Write-up and recover the flag.

## Objective

Reproduce the documented solution for Vault Cipher — HackCTF Crypto Challenge Write-up and recover the flag.

## Prerequisites

- No VPN, proxy, or external tooling was needed. This was a pure source-review and scripting exercise.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 5/6 snippets parsed; none executed.

## Indicators

- 1. Executive Summary
- 4. Phase 0 — File Enumeration
- 5.1 The leaked cipher
- 5.3 The critical observation

## Tools

python, file, radare2

## Phases

### analysis: 1. Executive Summary

SecureVault is a password manager whose backup agent encrypts vault exports with a custom stream cipher. The agent source (cipher.py) leaked alongside one captured export (capture.bin). The seed is secret and random. The cipher is a 64-bit Linear Congruential Generator (LCG) whose full state word is emitted directly into the keystream. Because every export is prefixed with the constant MAGIC = b"VAULTv01", the first eight keystream bytes are recoverable from the first eight ciphertext bytes. Tho

Documented artifact:
known MAGIC prefix
        ↓
ciphertext[0:8] XOR "VAULTv01"  →  LCG state s₁
        ↓
sₙ₊₁ = A·sₙ + C (mod 2⁶⁴)  →  entire keystream
        ↓
XOR with capture.bin  →  plaintext JSON
        ↓
read labels, skip the decoy  →  recovery-kit secret
        ↓
<REDACTED_FLAG>

### enumeration: 4. Phase 0 — File Enumeration

The first step was simply to see what the challenge shipped: Observations: 1. Two files only. No README, no key file, no service. The algorithm must be fully inferable from cipher.py. 2. capture.bin is tiny — 400 bytes. That is small enough to inspect byte-by-byte and to hold entirely in memory. 3. cipher.py is ~1 KB — small enough to read line by line and reason about completely. The size asymmetry is a useful signal: 400 bytes of ciphertext and a 1 KB cipher means the intended attack is almost

```bash
ls -la /home/boss/Works/ctf/Zero_trace/Vault_Cipher
total 8
drwxr-xr-x 1 boss boss   40 Oct 25 18:45 .
drwxr-xr-x 1 boss boss  248 Oct 25 18:45 ..
-rw-r--r-- 1 boss boss  400 Oct 25 18:44 capture.bin
-rw-r--r-- 1 boss boss 1078 Oct 25 18:45 cipher.py
```

### analysis: 5.1 The leaked cipher

Perform the documented 5.1 The leaked cipher step.

```python
#!/usr/bin/env python3
"""SecureVault export cipher  (internal build -- leaked from the backup agent).

This is the exact routine the backup agent uses to encrypt vault exports.
`capture.bin` was produced by encrypt(, seed) with a secret
per-run seed. The plaintext always begins with MAGIC.
"""

MAGIC = b"VAULTv01"
A = 6364136223846793005
C = 1442695040888963407
MASK = (1  bytes:
    """Keystream = concatenated 64-bit states of our fast internal PRNG."""
    s = seed & MASK
    out = bytearray()
    while len(out)  bytes:
    data = MAGIC + plaintext
    ks = keystream(seed, len(data))
    return bytes(a ^ b for a, b in zip(data, ks))

def decrypt(ciphertext: bytes, seed: int) -> bytes:
    ks = keystream(seed, len(ciphertext))
    data = bytes(a ^ b for a, b in zip(ciphertext, ks))
    assert data[:len(MAGIC)] == MAGIC, "bad seed"
    return data[len(MAGIC):]
```

### analysis: 5.3 The critical observation

A stream cipher is only as strong as the unpredictability of its keystream. Here the keystream is not a keyed hash of anything — it is the raw internal state of a deterministic generator, written out 8 bytes at a time. Two properties combine into an immediate break: 1. The first plaintext block is known (MAGIC). Therefore keystream bytes 0–7 are known. 2. The first keystream block is the complete first state, not a truncated or mixed value. Therefore the full 64-bit generator state is known. Fro

Documented artifact:
s₂ = A·s₁ + C mod 2⁶⁴
s₃ = A·s₂ + C mod 2⁶⁴
...

### analysis: 7.1 Failure F1 — `xxd` is not installed

The natural first command for a binary blob is a hex dump: Diagnosis: the host does not ship xxd (part of vim-common on many distros). This is a tooling dead end, not a challenge obstacle. Change of approach: fall back to od, which is part of coreutils and universally present. This produced a clean decimal-offset hex dump with an ASCII gutter: Takeaway: od -A d -t x1z is a fine substitute for xxd when it is missing. -A d gives byte offsets, -t x1z gives one-byte hex plus the ASCII gutter.

```bash
cd /home/boss/Works/ctf/Zero_trace/Vault_Cipher && xxd capture.bin | head -30
/usr/bin/bash: line 1: xxd: command not found
```

**Expected:** 0000000 97 65 e9 62 c5 f0 dd 44 5f 16 de 1b 05 60 24 81  >.e.b...D_....`$..9.Q%8...J."..%#...!..[.....-w.......^.~..\.S...H.j.zP......'.n.<
...
0000400

### analysis: 7.1 Failure F1 — `xxd` is not installed (command 2)

The natural first command for a binary blob is a hex dump: Diagnosis: the host does not ship xxd (part of vim-common on many distros). This is a tooling dead end, not a challenge obstacle. Change of approach: fall back to od, which is part of coreutils and universally present. This produced a clean decimal-offset hex dump with an ASCII gutter: Takeaway: od -A d -t x1z is a fine substitute for xxd when it is missing. -A d gives byte offsets, -t x1z gives one-byte hex plus the ASCII gutter.

```bash
od -A d -t x1z capture.bin
```

**Expected:** 0000000 97 65 e9 62 c5 f0 dd 44 5f 16 de 1b 05 60 24 81  >.e.b...D_....`$..9.Q%8...J."..%#...!..[.....-w.......^.~..\.S...H.j.zP......'.n.<
...
0000400

### analysis: 7.2 Length analysis

capture.bin is exactly 400 bytes. The cipher prepends 8 bytes of MAGIC, so: That is consistent with a small JSON document containing four short records. No padding, no block structure, no length field — another sign of a pure stream cipher.

Documented artifact:
400 ciphertext bytes - 8 MAGIC bytes = 392 bytes of JSON plaintext

### analysis: 7.3 Deriving the first state by hand

The first eight ciphertext bytes are: XOR byte by byte: So the first keystream block — and therefore the first LCG state — is: This is the entire break. Everything after it is arithmetic.

Documented artifact:
ct[0:8] = 97 65 e9 62 c5 f0 dd 44
MAGIC   = 56 41 55 4c 54 76 30 31   ("VAULTv01")

### analysis: 7.3 Deriving the first state by hand (command 2)

The first eight ciphertext bytes are: XOR byte by byte: So the first keystream block — and therefore the first LCG state — is: This is the entire break. Everything after it is arithmetic.

Documented artifact:
97^56=c1  65^41=24  e9^55=bc  62^4c=2e
c5^54=91  f0^76=86  dd^30=ed  44^31=75

### analysis: 7.3 Deriving the first state by hand (command 3)

The first eight ciphertext bytes are: XOR byte by byte: So the first keystream block — and therefore the first LCG state — is: This is the entire break. Everything after it is arithmetic.

Documented artifact:
s₁ = 0xc124bc2e9186ed75

### exploitation: 8.1 Failure F2 (live) — passing `s₁` straight to `decrypt()`

The first instinct after recovering s₁ is to call the provided decryptor: Result: Diagnosis. keystream() does not emit the seed; it advances first: So keystream(seed) begins with A·seed + C, i.e. state #1. The value recovered from the first ciphertext block is already state #1, not a seed. Passing it back in advances it again to state #2 and everything is shifted by one block. The MAGIC check then fails. This is a subtle and very common off-by-one when attacking PRNG-based ciphers: the recovered

```python
import cipher
ct = open("capture.bin", "rb").read()
s1 = int.from_bytes(bytes(a ^ b for a, b in zip(ct[:8], cipher.MAGIC)), "big")
cipher.decrypt(ct, s1)
```

**Expected:** AssertionError: bad seed

### exploitation: 8.1 Failure F2 (live) — passing `s₁` straight to `decrypt()` (command 2)

The first instinct after recovering s₁ is to call the provided decryptor: Result: Diagnosis. keystream() does not emit the seed; it advances first: So keystream(seed) begins with A·seed + C, i.e. state #1. The value recovered from the first ciphertext block is already state #1, not a seed. Passing it back in advances it again to state #2 and everything is shifted by one block. The MAGIC check then fails. This is a subtle and very common off-by-one when attacking PRNG-based ciphers: the recovered

```python
s = seed & MASK
while ...:
    s = (A * s + C) & MASK   # advance
    out += s.to_bytes(8, "big")  # then emit
```

**Expected:** AssertionError: bad seed

## Lessons Learned

- Unknown key does not imply unknown keystream.
- If the cipher exposes state or has known plaintext at a known offset, the keystream can be recovered without the key.
- Attack the construction, not the key.
- The prompt's "we never saw it" was a hint that brute force is the wrong axis.
- Distinguish seed, state, and output.
- s₁ = A·seed + C; passing s₁ back as a seed shifts the stream and fails.

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Vault_Cipher_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Vault_Cipher_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
