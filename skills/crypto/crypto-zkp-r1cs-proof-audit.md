---
id: crypto-zkp-r1cs-proof-audit
name: ZKP and R1CS circuit audit
description: "Audit zero-knowledge protocols and circuits for under-constrained witnesses, Fiat-Shamir flaws, setup/pairing mistakes, malleability, and transcript replay."
category: crypto
triggers: ["zkp", "zero knowledge", "zero-knowledge", "r1cs", "groth16", "plonk", "bulletproofs", "fiat-shamir", "circuit", "proof forgery", "sigma protocol"]
tools: ["python3"]
optional_tools: ["z3", "sage", "python3", "circom", "snarkjs"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 89
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, gap-crypto-zkp]
references: [skill:crypto-category-overview, skill:gap-crypto-zkp]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# ZKP and R1CS circuit audit

Use when a challenge exposes a prover/verifier, R1CS/circuit, sigma protocol,
SNARK/STARK verifier, or proof forgery check.

## Workflow

1. **Identify the protocol**: sigma/Schnorr, Fiat-Shamir, Groth16, PLONK,
   Bulletproofs, STARK, custom polynomial/commitment scheme. Write down what
   the verifier checks and what remains unchecked.
2. **Model the statement**: list public inputs, witness variables, constraints,
   challenge derivation, transcript ordering, and equality/comparison
   operators. Convert arithmetic constraints into a symbolic system.
3. **Look for classic breaks**:
   - under-constrained witness / missing range or boolean check
   - non-canonical field element or missing subgroup/identity check
   - weak Fiat-Shamir (challenge excludes a public input, points, or setup)
   - transcript replay/malleability or missing nullifier/domain separation
   - trusted-setup trapdoor, toxic waste, or pairing/curve validation mistakes
   - verifier accepting a constant/special point (infinity, zero, small order)
4. **Test with a model**: use Z3/Sage to solve a witness satisfying the actual
   verifier checks while violating the intended statement; reproduce with the
   verifier and capture a concrete accepted proof.
5. **Report**: show the missing constraint or transcript flaw, the forged
   public input/proof, and the verification output.

## Evidence checklist

```text
protocol: groth16 | plonk | schnorr | custom
public_inputs: [...]
missing_constraint: ...
tool: z3 / sage / custom prover
verifier_result: accepted (exit=0)
```

Do not assume “cryptography library used” means sound; inspect the exact
constraint or pairing equations in the challenge source.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["verify", "proof", "witness", "r1cs", "constraint", "nullifier", "challenge", "pairing", "circuit", "public"]
optional = ["z3", "sage", "python3", "circom", "snarkjs"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
