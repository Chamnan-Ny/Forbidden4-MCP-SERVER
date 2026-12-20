---
id: gap-crypto-meet-in-the-middle
name: Meet-in-the-middle attacks
description: Split a double encryption, subset-sum, or collision search into two halves and match the middle.
category: crypto
triggers: [meet-in-the-middle, mitm, double encryption, subset sum, birthday]
tools: [python3, pycryptodome]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 76
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-letter-soup-crypto-a9283d]
references: [skill:crypto-category-overview, skill:challenge-letter-soup-crypto-a9283d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Meet-in-the-middle attacks

## Steps

### 1. Identify the structure

Check whether the challenge is `C = E_k2(E_k1(P))`, a subset-sum target, or a collision/birthday search. The common factor is a search space that splits into two independent halves.

```bash
strings -a "{attachment}" | grep -iE 'encrypt|decrypt|subset|sum|key|round' | head -40
```

### 2. Double encryption: match encrypt/decrypt halves

```python
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

plaintext = b"<known_plaintext>"
ciphertext = bytes.fromhex("<ciphertext_hex>")
k1_max = 1 << 20   # adapt to the real key space
k2_max = 1 << 20

table = {}
for k1 in range(k1_max):
    key = k1.to_bytes(16, "big")
    ct = AES.new(key, AES.MODE_ECB).encrypt(pad(plaintext, 16))
    table[ct] = k1

for k2 in range(k2_max):
    key = k2.to_bytes(16, "big")
    pt = AES.new(key, AES.MODE_ECB).decrypt(ciphertext)
    if pt in table:
        print("k1", table[pt], "k2", k2)
        break
```

For DES use 8-byte keys and `DES.new`; for 3DES reduce the effective keyspace.

### 3. Subset sum: enumerate half-sums

```python
weights = [<w0>, <w1>, ...]
target = <target_sum>
mid = len(weights) // 2
def sums(arr):
    out = {}
    for mask in range(1 << len(arr)):
        s = sum(arr[i] for i in range(len(arr)) if (mask >> i) & 1)
        out.setdefault(s, mask)
    return out
L = sums(weights[:mid]); R = sums(weights[mid:])
for s, m in L.items():
    if target - s in R:
        print("mask left", bin(m), "right", bin(R[target - s]))
```

## Expected

A pair of keys, a subset mask, or a collision that unlocks the next stage.
