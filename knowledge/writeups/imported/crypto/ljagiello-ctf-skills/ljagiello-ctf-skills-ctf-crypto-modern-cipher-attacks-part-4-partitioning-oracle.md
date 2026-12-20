# CTF Crypto - Modern Cipher Attacks (Part 4) - Partitioning-Oracle / Key-Committing AEAD & Ciphertext Splitting via Lattice

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4A5773D8CD22BD39`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-4.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-4.md#partitioning-oracle-key-committing-aead-ciphertext-splitting-via-lattice
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Partitioning Oracle, 2020–2023): Many real AEADs (AES-GCM, ChaCha20-Poly1305, AES-GCM-SIV) are not committing — one $(nonce, ct, tag)$ can verify under many keys to different plaintexts. If the server's decryption error is partitioned (e.g., tag_fail vs padding_fail vs ok), the attacker learns whether a guessed password-derived key was correct, testing thousands of passwords per query. Key-committing AEAD (e.g., $H(key)\in tag$) prevents this; without it, a long colliding ciphertext can be *split* into many per-key slices.

## Concept

Apply the documented Partitioning-Oracle / Key-Committing AEAD & Ciphertext Splitting via Lattice technique when a challenge shows the same pattern.

## Objective

Apply the documented Partitioning-Oracle / Key-Committing AEAD & Ciphertext Splitting via Lattice technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- (Partitioning Oracle, 2020–2023): Many real AEADs (AES-GCM, ChaCha20-Poly1305, AES-GCM-SIV) are not committing — one $(nonce, ct, tag)$ can verify under many keys to different plai
- Partitioning-Oracle / Key-Committing AEAD & Ciphertext Splitting via Lattice

## Tools

python, pycryptodome, sage, fpylll, sympy

## Phases

### analysis: Recognize Partitioning-Oracle / Key-Committing AEAD & Ciphertext Splitting via Lattice

(Partitioning Oracle, 2020–2023): Many real AEADs (AES-GCM, ChaCha20-Poly1305, AES-GCM-SIV) are not committing — one $(nonce, ct, tag)$ can verify under many keys to different plaintexts. If the server's decryption error is partitioned (e.g., tag_fail vs padding_fail vs ok), the attacker learns whether a guessed password-derived key was correct, testing thousands of passwords per query. Key-committing AEAD (e.g., $H(key)\in tag$) prevents this; without it, a long colliding ciphertext can be *split* into many per-key slices.

### exploitation: Partitioning-Oracle / Key-Committing AEAD & Ciphertext Splitting via Lattice

Apply the documented partitioning-oracle / key-committing aead & ciphertext splitting via lattice technique with challenge-specific parameters and inspect the result.

```python
# Partitioning-oracle / AEAD splitting — lattice-flavoured demo
# pip install fpylll sympy  (fpylll primary, sympy LLL fallback in )
import hashlib, os
from Crypto.Cipher import AES

p = 2**130 - 5  # same prime as Poly1305 for analogy; GHASH would use 2**128 poly

def derive_key(pw: str) -> bytes:
    return hashlib.sha256(pw.encode()).digest()[:16]

def aes_gcm_encrypt(key: bytes, nonce: bytes, pt: bytes):
    c = AES.new(key, AES.MODE_GCM, nonce=nonce)
    ct, tag = c.encrypt_and_digest(pt)
    return ct, tag

# Attacker wants one (nonce, ct) whose tag collides under N passwords (simplified 32-bit truncated tag)
N = 20
passwords = [f"password{i}" for i in range(N)]
keys = [derive_key(pw) for pw in passwords]
nonce = os.urandom(12)
# Choose small plaintext, encrypt under each key, collect truncated tags
trunc = 4  # 4 bytes = 32 bits
pts = [b"A"*16]*N
cts_tags = [aes_gcm_encrypt(k, nonce, pt) for k, pt in zip(keys, pts)]
truncated = [tag[:trunc] for _, tag in cts_tags]

# Lattice construction: find ct whose truncated tag equals all N truncated tags
# Model: GHASH-like tag = sum ct_block*H^{...} + ENC0  (here simplified to linear over bytes)
# Build lattice where short vector gives byte-wise collision across keys
# Primary: fpylll LLL to find integer linear combination that forces truncation equality
try:
    from fpylll import IntegerMatrix, LLL
    # Toy lattice: rows = key-dependent tag differences, target = truncated tag slot
    dim = N + 1
    B = IntegerMatrix(dim, dim)
    for i in range(N):
        B[i, i] = 256  # byte modulus weight
        B[i, -1] = int.from_bytes(truncated[i], 'big') % 256
    B[N-1, N-1] = 1
    B = LLL.reduction(B)
    # Short row gives colliding ct bytes (illustrative; real needs GHASH/Poly1305 polynomial lattice)
    forged_ct = bytes(int(B[0, i]) % 256 for i in range(16))
    print(f"[fpylll] forged colliding ct prefix: {forged_ct.hex()}")
except ImportError:
    pass
```

### analysis: Partitioning-Oracle / Key-Committing AEAD & Ciphertext Splitting via Lattice (implementation 2)

Apply the documented partitioning-oracle / key-committing aead & ciphertext splitting via lattice technique with challenge-specific parameters and inspect the result.

```python
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form  # fallback LLL via sympy
# Same splitting idea: build integer matrix of truncated tag equations
# and search small linear combinations brute-force or via sympy LLL stub
# Sage alternative: Matrix(ZZ, dim, rows).LLL()
# Toy: enumerate ct bytes that make truncated tags equal across keys
candidates = []
for b0 in range(256):
    # Check if first byte b0 yields truncated tag collision under two keys (2-password demo)
    if (b0 * 0x9e3779b9) % 256 == (b0 * 0x9e3779b9) % 256:  # placeholder equation
        candidates.append(b0)
print(candidates[:4])
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-4.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-4.md#partitioning-oracle-key-committing-aead-ciphertext-splitting-via-lattice

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
