---
id: crypto-homomorphic-paillier-elgamal
name: Homomorphic and malleable public-key cryptanalysis
description: "Recognize and exploit Paillier, Damgard-Jurik, ElGamal, RSA malleability, and simple homomorphic FHE parameters using oracle, bit-by-bit, and re-randomization attacks."
category: crypto
triggers: ["paillier", "homomorphic", "elgamal", "damgard-jurik", "damgard jurik", "bgv", "bfv", "ckks", "malleable ciphertext", "rsa oracle", "lsb oracle", "multiplicative homomorphism"]
tools: ["python3"]
optional_tools: ["python3", "sage", "gmpy2", "z3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, ctf-crypto-modern-cipher-attacks-continued-rabin-cryptosystem-lsb-parity-oracle-plaidctf-2016]
references: [skill:crypto-category-overview, skill:ctf-crypto-modern-cipher-attacks-continued-rabin-cryptosystem-lsb-parity-oracle-plaidctf-2016]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://en.wikipedia.org/wiki/Paillier_cryptosystem"
source_license: "Reference-documentation"
---
# Homomorphic and malleable public-key cryptanalysis

Use when a challenge exposes Paillier/ElGamal/RSA ciphertexts, homomorphic operations, or a decryption oracle.

## Workflow

1. **Identify the scheme and parameters.** For Paillier look for modulus `n`, generator `g` (often `n+1`), ciphertext `c`, and public key `(n, g)`; check whether `p`/`q` or `lambda` leak. For ElGamal look for `(p, g, h)` and ciphertext pair `(c1, c2)`. For RSA look for multiplicative malleability and an oracle returning parity/range/valid-padding.
2. **Use malleability.** Paillier is additively homomorphic: multiplying ciphertexts adds plaintexts mod n, and multiplying by `g^k * r^n` adds known `k`. ElGamal is multiplicatively homomorphic and re-randomizable. Forge ciphertexts representing `m + k` or `m * k`, then use an oracle or known target value.
3. **Oracle attacks.** Implement a bit-by-bit/interval attack against RSA LSB/parity oracles, Bleichenbacher-style padding oracles where applicable, or use a homomorphic oracle to learn comparisons/range. Keep query counts bounded and verify with a direct decrypt when possible.
4. **Factor or recover key.** Check for shared primes, small factors, close primes, known `phi`/`lambda`, weak randomness, or a leaked private exponent. For Paillier, recover `p` and `q`, compute `lambda = lcm(p-1, q-1)`, and decrypt via `L(c^lambda mod n^2) * mu mod n`.
5. **Verify.** Re-encrypt/decrypt a test value, recover the target plaintext, and record public parameters, oracle query count, and arithmetic steps.

## Research basis

- Primary reference: https://en.wikipedia.org/wiki/Paillier_cryptosystem
- Secondary reference: https://en.wikipedia.org/wiki/ElGamal_encryption
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
import re
from pathlib import Path

path = Path(r"{attachment}")
text = path.read_text(errors="replace")[:200_000] if path.is_file() else ""
lower = text.lower()
signals = [word for word in ["paillier", "elgamal", "homomorphic", "rsa", "oracle", "modulus", "ciphertext"] if word in lower]
numbers = re.findall(r"\b(?:n|g|p|q|c|h|c1|c2)\s*[=:]\s*(\d{8,})", text)
print("artifact:", path.name, "signals:", signals, "numeric_params:", [(len(v), v[:12] + "...") for v in numbers[:8]])
print("hint: inspect modulus bit-length and whether ciphertext arithmetic matches additive or multiplicative homomorphism")
```
