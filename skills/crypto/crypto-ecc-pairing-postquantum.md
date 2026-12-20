---
id: crypto-ecc-pairing-postquantum
name: Advanced ECC, pairing, and post-quantum attacks
description: "Attack ECC/pairing and post-quantum challenges via invalid curves, twists, anomalous curves, small subgroups, MOV, nonce/fault flaws, and LWE parameter issues."
category: crypto
triggers: ["elliptic curve", "ecc", "ecdsa", "ecdh", "pairing", "bls", "invalid curve", "anomalous", "smart attack", "mov attack", "post-quantum", "kyber", "dilithium", "mayo"]
tools: ["python3"]
optional_tools: ["sage", "python3", "fpylll", "z3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, ctf-crypto-post-quantum-recognition-ml-kem-ml-dsa-estimator-module-lwe-ml-kem-kyber-recognition-g7]
references: [skill:crypto-category-overview, skill:ctf-crypto-post-quantum-recognition-ml-kem-ml-dsa-estimator-module-lwe-ml-kem-kyber-recognition-g7]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Advanced ECC, pairing, and post-quantum attacks

Use for non-standard curves, custom ECDH/signature code, pairing checks, BLS,
or post-quantum toy parameters.

## Workflow

1. **Inspect group parameters**: prime field, curve equation, order/cofactor,
   generator validity, point validation on receive, scalar range, and any
   custom serialization/compression quirks.
2. **Select the ECC attack**:
   - invalid-curve/twist attack when the peer multiplies attacker points
     without checking they lie on the expected curve; recover scalar via CRT
     over small-order points (query budget permitting)
   - small-subgroup/Pohlig-Hellman when order is smooth or subgroup checks miss
   - anomalous curve / Smart attack when `#E = p` (use p-adic lifting;
     Jacobian coordinates avoid non-invertible denominators)
   - MOV/embedding attack for low embedding degree, pairing misuse, rogue-key
     or missing subgroup checks on BLS verification
   - GLV/CM endomorphism or fault injection when scalar bits can be flipped
3. **Signatures**: check nonce reuse/bias (link to `crypto-lattice-cvp-hnp-lwe`),
   missing low-S canonicalization, message-hash confusion, public-key
   recovery edge cases, and faulted signatures.
4. **Post-quantum**: recognize ML-KEM/Kyber-style Module-LWE, ML-DSA/Dilithium,
   NTRU, and custom LWE; flatten ring/module equations, estimate bounds, and
   apply lattice reduction; check for deterministic/nonce-reused signing or
   faulty sampling.
5. **Verify** recovered scalar/plaintext by re-deriving public keys, shared
   secrets, or verifying a signature with the unmodified implementation.

## Guardrails

Validate points before trusting outputs; test candidate scalars against a
fresh oracle response. For pairing checks, verify both pairing equality and
subgroup membership, not just the final boolean.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["curve", "p =", "a =", "b =", "order", "point", "shared", "signature", "nonce", "public", "pairing"]
optional = ["sage", "python3", "fpylll", "z3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
