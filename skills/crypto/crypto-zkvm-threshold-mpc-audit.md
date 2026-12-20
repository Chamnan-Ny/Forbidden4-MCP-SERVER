---
id: crypto-zkvm-threshold-mpc-audit
name: zkVM, circuit, and threshold-MPC security audit
description: "Audit Circom/Noir/zkVM circuits, trusted setup, verifier contracts, and threshold ECDSA/EdDSA/MPC protocols for underconstrained signals, missing constraints, setup/prover bugs, and nonce/transcript mistakes."
category: crypto
triggers: ["zkvm", "circom", "snarkjs", "noir", "groth16", "plonk", "trusted setup", "threshold ecdsa", "threshold signature", "mpc", "frost", "r1cs"]
tools: ["python3"]
optional_tools: ["python3", "circom", "snarkjs", "forge", "sage", "node", "z3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, crypto-zkp-r1cs-proof-audit]
references: [skill:crypto-category-overview, skill:crypto-zkp-r1cs-proof-audit]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://docs.circom.io/"
source_license: "Reference-documentation"
---
# zkVM, circuit, and threshold-MPC security audit

Use for authorized ZK/MPC CTF challenges, circuit source, Solidity verifiers, or protocol transcripts.

## Workflow

1. **Map the statement and proof system.** Identify circuit language/framework (Circom/Groth16/PLONK/Noir/Halo2/zkVM), field modulus, public/private signals, R1CS/constraint layout, trusted-setup powers/toxicity, verifier contract, and proof serialization. For threshold protocols list parties, sharing scheme, key refresh, presigning, and transcript binding.
2. **Audit constraints and verifier.** Check every witness variable is constrained (underconstrained signals, missing `===`/range checks, bit-length/comparison soundness, non-deterministic division/inverse, aliasing arrays/signals, unused outputs), public input ordering, Fiat-Shamir transcript domain separation, and verifier checks (pairing points, nullifiers, malleability).
3. **Audit setup and proving.** Look for reused/weak toxic waste, setup contribution omission, small subgroup/zero point acceptance, proof malleability, missing `verify` call in wrapper, and zkVM guest/host boundary bugs (unchecked precompile, syscall, memory mapping, host-provided hints).
4. **Audit threshold/MPC protocol.** Check nonce reuse, missing participant/index binding, rogue-key attacks, Paillier/proof-of-knowledge validation, transcript ordering, share refresh, and fault/replay handling. For ECDSA, test whether partial signatures can recover the full nonce.
5. **Verify.** Produce a concrete forged proof, false statement acceptance, leaked witness, or extracted signing key, and verify with the challenge verifier/contract. Record constraints/transcript lines, equations, and reproducible proof bytes.

## Research basis

- Primary reference: https://docs.circom.io/ and https://docs.snarkjs.dev/
- Secondary reference: https://www.rfc-editor.org/rfc/rfc9591 (FROST) and https://noir-lang.org/docs/
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"pragma circom", b"structured", b"component main", b"snarkjs", b"verifier", b"pairing", b"r1cs", b"groth16", b"frost"]
hits = [term.decode() for term in terms if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "zk_mpc_signals:", hits)
print("next: inspect constraints/verifier/setup and transcript binding; check underconstrained signals or nonce reuse")
```
