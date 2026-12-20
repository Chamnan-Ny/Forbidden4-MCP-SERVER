---
id: crypto-coppersmith-oracle-chain
name: Coppersmith, RSA edge cases, and padding-oracle chains
description: "Organize RSA attacks from parameter triage through Coppersmith/partial-key/lattice methods and adaptive padding/parity oracle exploitation."
category: crypto
triggers: ["rsa", "coppersmith", "boneh-durfee", "wiener", "bleichenbacher", "padding oracle", "parity oracle", "implicit factoring", "partial key", "hastad"]
tools: ["python3"]
optional_tools: ["sage", "python3", "fpylll", "openssl"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, crypto-attack-matrix]
references: [skill:crypto-category-overview, skill:crypto-attack-matrix]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Coppersmith, RSA edge cases, and padding-oracle chains

Use for RSA parameter attacks and interactive RSA/decryption oracles.

## Workflow

1. **Triage parameters** with `rsa_attack`/gcd checks: factor small primes,
   Fermat close primes, common modulus/factor across keys, small `e`/low
   exponent, Wiener small `d`, known partial `p`/`d`/`phi` bits, and shared
   prime batches.
2. **Algebraic attacks**: apply Coppersmith small-root (univariate or
   multivariate) for stereotyped messages or partial key bits; implicit
   factoring for shared/partial bits; Franklin-Reiter/related-message;
   Hastad broadcast; Boneh-Durfee for small `d` when Wiener fails.
3. **Interactive oracles** (Bleichenbacher padding oracle, parity/LSB oracle,
   timing/signature oracle): model the oracle bit or interval, keep a state
   machine of candidate intervals, respect request/quota limits, and recover
   plaintext deterministically. For confirmation oracles use the dedicated
   oracle/ECDH helpers when available.
4. **Filter results** by valid flag/plaintext structure and verify with a fresh
   encryption/signature check. Re-run if a boundary condition (math ceil/floor,
   leading zero byte, block size) causes an off-by-one interval.
5. **Escalate** to a lattice construction if noisy/partial bits are present
   (see `crypto-lattice-cvp-hnp-lwe`).

## Failure branches

If direct factoring fails, inspect the challenge source for custom key
generation, reused primes, weak randomness, textbook padding, or an oracle
leak. Do not brute-force large RSA parameters without a proven bound.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["n =", "e =", "c =", "modulus", "prime", "oracle", "padding", "signature", "parity", "bits"]
optional = ["sage", "python3", "fpylll", "openssl"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
