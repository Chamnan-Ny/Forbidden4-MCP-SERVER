---
id: gap-crypto-zkp
name: ZKP and proof forgery
description: Inspect Fiat-Shamir/Schnorr-style proofs for challenge or transcript weaknesses.
category: crypto
triggers: [zkp, zero knowledge, fiat shamir, schnorr, proof]
tools: [python3]
artifacts: [.txt, .json, .py]
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-zerologon-e9fb2f]
references: [skill:crypto-category-overview, skill:challenge-zerologon-e9fb2f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ZKP

## Steps

### 1. Inspect proof values

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore")
print(text[:2000])
# Identify commitments, challenges, responses, and the Fiat-Shamir hash input.
```

### 2. Check challenge derivation

```bash
# Verify whether the challenge is bound to the statement/session.
# A missing transcript field often permits proof replay or forgery.
echo "Compare challenge = H(commitment) vs H(commitment||statement||session)."
```

## Expected

A proof that accepts a false statement or reveals the witness/flag.
