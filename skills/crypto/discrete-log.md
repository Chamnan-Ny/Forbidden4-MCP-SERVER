---
id: gap-crypto-discrete-log
name: Discrete logarithm solving
description: Solve discrete logs with BSGS, Pohlig-Hellman, sympy, or Sage depending on group size and smoothness.
category: crypto
triggers: [discrete log, dlog, pohlig-hellman, bsgs, smooth order, baby-step giant-step]
tools: [python3, sympy, sage]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 76
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-refill-on-soup-crypto-c50e9f]
references: [skill:crypto-category-overview, skill:challenge-refill-on-soup-crypto-c50e9f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Discrete logarithm solving

## Steps

### 1. Identify the group and its order

```python
from sympy import factorint
p = <prime>
g = <generator>
h = <target>
n = p - 1
print(factorint(n))
```

If the order is smooth (all factors small), Pohlig-Hellman is fast. If it is a large prime, BSGS or a specialized attack is needed.

### 2. Small/modular groups with sympy

```python
from sympy.ntheory.residue_ntheory import discrete_log
x = discrete_log(p, h, g)
print(x)
```

### 3. Baby-step giant-step (pure Python)

```python
from math import isqrt, gcd

def bsgs(g, h, p, n=None):
    n = n or p - 1
    m = isqrt(n) + 1
    table = {}
    e = 1
    for j in range(m):
        table.setdefault(e, j)
        e = e * g % p
    factor = pow(g, -m, p)
    y = h
    for i in range(m + 1):
        if y in table:
            return i * m + table[y]
        y = y * factor % p
    return None

print(bsgs(g, h, p))
```

### 4. Smooth order / Elliptic curves

Use Pohlig-Hellman per prime factor, or Sage:

```python
# Sage
# E = EllipticCurve(GF(p), [a, b]); P = E(gx, gy); Q = E(hx, hy)
# x = discrete_log(Q, P, ord=P.order(), operation='+')
```

## Expected

The discrete log `x`, which is usually the private key or the flag seed.
