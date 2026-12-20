---
id: crypto-garbled-circuits-secret-sharing
name: Garbled circuits, secret sharing, and constraint-solving crypto
description: "Recover secrets from garbled-circuit metadata/delta leaks, deterministic Shamir sharing, substitution constraints, and hybrid solver formulations."
category: crypto
triggers: ["garbled circuit", "free xor", "secret sharing", "shamir", "polynomial", "substitution", "bigram", "constraint solving", "smt", "z3 crypto"]
tools: ["python3"]
optional_tools: ["z3", "sage", "python3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, cryptohack-rsa-secret-sharing]
references: [skill:crypto-category-overview, skill:cryptohack-rsa-secret-sharing]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Garbled circuits, secret sharing, and constraint-solving crypto

Use when a crypto challenge hides the secret in an unusual algebraic or
constraint structure rather than a textbook cipher.

## Workflow

1. **Identify the primitive**: garbled/boolean circuit, Shamir/polynomial
   sharing, substitution/transposition cipher with constraints, linear system
   over a finite field, or mixed combinatorial/algebraic puzzle.
2. **Garbled circuits**: check whether rows leak a free-XOR delta (`E(a,b)`
   relationships), whether output labels are reused, or whether metadata leaks
   wire labels; recover the delta then translate labels to wires and evaluate
   the circuit or extract the target input.
3. **Secret sharing / finite fields**: inspect coefficient generation and
   evaluation points; if coefficients are deterministic/low-entropy, recover
   the secret via polynomial GCD (`gcd(x^p - x, h(x))`) or linear algebra over
   GF(p); watch for reused randomness.
4. **Constraint problems**: encode substitution/bigram/format constraints as a
   CSP/SAT/SMT model (Z3 or a custom propagator) and include language/flag
   format constraints; solve and verify the candidate against the challenge
   oracle/checker.
5. **Emit a reproducible solver script** and record the constraints used.

## Guardrails

Keep field arithmetic exact (never float), check modulus degree/primality,
and validate solutions against all original equations before claiming a flag.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["share", "polynomial", "mod", "circuit", "gate", "label", "xor", "cipher", "bigram", "constraint"]
optional = ["z3", "sage", "python3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
