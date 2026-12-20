---
id: gap-crypto-rsa-small-exponent
name: RSA small-exponent attacks
description: Recover RSA plaintext when e is small and m^e < n, or when the same message is broadcast across moduli.
category: crypto
triggers: [rsa, small exponent, low exponent, e=3, hastad, broadcast]
tools: [python3, sympy, sage]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-blackcat-malware-211-solves-50-points-1ba681]
references: [skill:crypto-category-overview, skill:challenge-blackcat-malware-211-solves-50-points-1ba681]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [gmpy2]
---
# RSA small-exponent attacks

## Steps

### 1. Parse and take the integer root

```python
import pathlib, gmpy2
from Crypto.PublicKey import RSA

key = RSA.import_key(pathlib.Path("{attachment}").read_bytes())
c = <ciphertext_int>
e = key.e
print("n bits", key.n.bit_length(), "e", e)

root, exact = gmpy2.iroot(c, e)
if exact:
    m = int(root)
    print(m.to_bytes((m.bit_length() + 7) // 8, "big"))
else:
    print("not exact: m^e >= n, try Coppersmith or broadcast")
```

### 2. Broadcast (Håstad) — same message, several moduli

```python
import gmpy2
from sympy.ntheory.modular import crt

e = <exponent>
c_list = [<c1>, <c2>, <c3>]
n_list = [<n1>, <n2>, <n3>]
m_e, _ = crt(n_list, c_list)
root, exact = gmpy2.iroot(int(m_e), e)
print(int(root).to_bytes(512, "big") if exact else "not exact")
```

### 3. If the root is not exact

Use Coppersmith when the plaintext has known structure (`m = m0 + x` with small
`x`), or Franklin-Reiter for related messages under the same modulus. Sage is the
practical environment for both.

## Expected

Recovered plaintext or flag from the small-exponent weakness.
