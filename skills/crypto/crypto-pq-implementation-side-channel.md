---
id: crypto-pq-implementation-side-channel
name: Post-quantum implementation attacks (ML-KEM, ML-DSA, SLH-DSA)
description: "Analyze post-quantum cryptography implementations for side-channel, fault, decoding, sampling, and oracle flaws; exploit timing, decapsulation failures, rejection sampling, masking, or malformed ciphertext handling in authorized labs."
category: crypto
triggers: ["ml-kem", "ml-dsa", "kyber", "dilithium", "sphincs+", "post-quantum", "pqc", "decapsulation", "side-channel", "lattice side channel", "fault attack"]
tools: ["python3"]
optional_tools: ["python3", "gdb", "sage", "z3", "qemu-system-x86_64", "chipwhisperer"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, crypto-side-channel-power-analysis]
references: [skill:crypto-category-overview, skill:crypto-side-channel-power-analysis]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://csrc.nist.gov/pubs/fips/203/final"
source_license: "Reference-documentation"
---
# Post-quantum implementation attacks (ML-KEM, ML-DSA, SLH-DSA)

Use for authorized CTF/PQC lab implementations, traces, or binaries implementing Kyber/ML-KEM, Dilithium/ML-DSA, or SPHINCS+/SLH-DSA.

## Workflow

1. **Identify scheme and parameters.** Determine FIPS 203 ML-KEM (512/768/1024), FIPS 204 ML-DSA (44/65/87), FIPS 205 SLH-DSA, or older Kyber/Dilithium/SPHINCS+ round constants, matrix seed `rho`, NTT/pointwise operations, sampling (`CBD`, rejection), compression/decompression, and encoding. Confirm implementation variant (reference, AVX2, masked, hardware).
2. **Map leakage/attack surface.** Look for secret-dependent branches/memory access (NTT butterflies, rejection sampling, message comparison), non-constant-time `compress`/`decompress`, decapsulation failure oracles (`Implicit rejection` vs explicit error), FO transform validity checks, malformed ciphertext/secret-key decoding, and fault injection targets (NTT, message decode, signature rejection).
3. **Exploit in lab.** For ML-KEM, test chosen-ciphertext decapsulation oracles, timing/power on message recovery, and fault attacks to recover `s`/`m`; for ML-DSA, target nonce `y`/rejection leaks, `ct0`/hint encoding, or fault-induced signature reuse; for SLH-DSA, index reuse/hash leakage. Use traces, chosen inputs, or binaries supplied by the challenge.
4. **Model and recover key.** Correlate leakage with secret coefficients or bits, use lattice/CVP or maximum-likelihood decoding to recover the key/message, and account for masking/randomization/shuffling countermeasures. Validate key recovery against public key or decryption oracle.
5. **Evidence.** Save scheme/params, traces/inputs, leakage model, recovered secret/message, and verification output. Keep fault/timing tests bounded and local.

## Research basis

- Primary reference: https://csrc.nist.gov/pubs/fips/203/final (ML-KEM), https://csrc.nist.gov/pubs/fips/204/final (ML-DSA), https://csrc.nist.gov/pubs/fips/205/final (SLH-DSA)
- Secondary reference: https://pq-crystals.org/ (Kyber/Dilithium reference resources)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"kyber", b"ml-kem", b"dilithium", b"ml-dsa", b"ntt", b"poly", b"cbd", b"fips 203", b"fips 204", b"decaps"]
hits = [term.decode() for term in terms if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "pq_signals:", hits)
print("next: identify scheme/params, inspect constant-time/decoding/fault paths, collect bounded traces/oracle pairs")
```
