---
id: crypto-lfsr-berlekamp-massey
name: LFSR recovery with Berlekamp-Massey and correlation
description: "Recover linear-feedback shift register taps and state from known keystream or plaintext, handle bit/byte order, and escalate to correlation or algebraic attacks on filtered generators."
category: crypto
triggers: ["lfsr", "linear feedback shift register", "berlekamp-massey", "berlekamp massey", "stream cipher", "known keystream", "feedback polynomial", "galois lfsr", "correlation attack"]
tools: ["python3"]
optional_tools: ["python3", "sage", "z3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-cybench-target-report-slcg-3b8977]
references: [skill:crypto-category-overview, skill:challenge-cybench-target-report-slcg-3b8977]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://en.wikipedia.org/wiki/Berlekamp%E2%80%93Massey_algorithm"
source_license: "Reference-documentation"
---
# LFSR recovery with Berlekamp-Massey and correlation

Use when a challenge artifact contains a stream cipher, LFSR implementation, or keystream samples.

## Workflow

1. **Recover known keystream.** Use a known plaintext header, repeated nonce, or ciphertext XOR with a known format. Test byte/bit orderings (MSB/LSB, per-byte reverse), word widths, and whether the output uses filter/combiner functions or only a single LFSR.
2. **Measure linear complexity.** Run Berlekamp-Massey over GF(2) on the keystream bits. If linear complexity stabilizes at L with a consistent feedback polynomial, reconstruct the register and predict later bits. Implement both Fibonacci (shift) and Galois (taps XORed into state) forms and verify against the observed bits.
3. **Resolve ambiguity.** Check polynomial orientation (reciprocal polynomial), initial state endianness, and whether output taps are taken before/after the clock. Validate by predicting a held-out suffix before decrypting the target ciphertext.
4. **Escalate when nonlinear.** For filtered/combiner generators, look for correlation between output and one LFSR (fast correlation attack) or recover states with linear algebra/Z3 from observed output bits. For shrinking/self-shrinking or irregular clocking, model the clocking rule explicitly.
5. **Recover and verify.** Decrypt the artifact and confirm a coherent message or challenge marker. Record the recovered polynomial, initial state, tap convention, and the known-plaintext offset used.

## Evidence

Write the polynomial, state, ordering, and a held-out prediction check to the workspace. Do not claim success from a high linear complexity alone.

## Research basis

- Primary reference: https://en.wikipedia.org/wiki/Berlekamp%E2%80%93Massey_algorithm
- Secondary reference: https://csrc.nist.gov/pubs/sp/800/22/r1/update/1/final (statistical tests for random/stream generators)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:8192] if path.is_file() else b""
bits = [(byte >> shift) & 1 for byte in data[:2048] for shift in range(7, -1, -1)]

def berlekamp_massey(seq):
    c = [1] + [0] * len(seq)
    b = [1] + [0] * len(seq)
    l, m, last = 0, 1, 1
    for n in range(len(seq)):
        d = seq[n]
        for i in range(1, l + 1):
            d ^= c[i] & seq[n - i]
        if d == 1:
            t = c[:]
            for j in range(len(seq) - m):
                c[j + m] ^= b[j]
            if 2 * l <= n:
                l, b, last, m = n + 1 - l, t, d, 1
            else:
                m += 1
        else:
            m += 1
    return l, c[: l + 1]

if len(bits) >= 64:
    complexity, taps = berlekamp_massey(bits)
    print("artifact:", path.name, "bytes_scanned:", len(data), "linear_complexity:", complexity, "taps_prefix:", taps[:16])
else:
    print("artifact:", path.name, "too_short_for_bm:", len(bits))
```
