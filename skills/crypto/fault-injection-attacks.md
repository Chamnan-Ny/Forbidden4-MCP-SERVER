---
id: gap-crypto-fault-injection
name: Fault injection attacks
description: Recover keys from faulty RSA/ECDSA outputs caused by glitches, instruction skips, or CRT faults.
category: crypto
triggers: [fault injection, glitch, faulty signature, crt fault, bellcore, rowhammer]
tools: [python3, sage]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, cryptohack-d-phi-enc]
references: [skill:crypto-category-overview, skill:cryptohack-d-phi-enc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
optional_tools: [gmpy2]
---
# Fault injection attacks

## Steps

### 1. Identify the fault model

Determine whether the artifact contains faulty RSA signatures, faulty ECDSA signatures, or a binary with a glitchable check. Look for repeated signatures over the same message, a single-bit difference, or a CRT exponentiation path.

```bash
strings -a "{attachment}" | grep -iE 'fault|glitch|sign|verify|crt' | head -40
python3 - <<'PY'
import pathlib, re
data = pathlib.Path("{attachment}").read_bytes()
print("size", len(data), "hex", data[:32].hex())
PY
```

### 2. RSA CRT fault: factor the modulus

A faulty CRT signature `s` over message `m` leaks a factor of `n`:

```python
from math import gcd

n = <modulus>
e = <exponent>
m = <message_int>
s = <faulty_signature>
g = gcd(pow(s, e, n) - m, n)
print("factor", g, "cofactor", n // g)
```

If `g` is 1 or `n`, the signature was not faulty; collect more samples.

### 3. ECDSA fault: recover the nonce

With two signatures over the same message where one is faulty, the nonce difference is small. Model it as a hidden-number/lattice problem in Sage:

```python
# Sage: small nonce difference between two faulty signatures
n = <curve_order>
r1, s1 = <sig1>
r2, s2 = <sig2>
z = <message_hash>
# s1*k1 - s2*k2 = z1 - z2 (mod n); solve the bounded-difference lattice
```

## Expected

A recovered RSA factor or ECDSA private key, then decrypt/forge the target artifact.
