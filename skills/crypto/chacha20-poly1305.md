---
id: gap-crypto-chacha20-poly1305
name: ChaCha20 and Poly1305 attacks
description: Exploit nonce reuse, keystream reuse, and Poly1305 key recovery in ChaCha20-Poly1305 constructions.
category: crypto
triggers: [chacha20, poly1305, nonce reuse, aead, stream cipher]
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
depends_on: [crypto-category-overview, cryptohack-substitution-cipher-iii]
references: [skill:crypto-category-overview, skill:cryptohack-substitution-cipher-iii]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ChaCha20 and Poly1305 attacks

## Steps

### 1. Identify the construction and nonce handling

```python
from Crypto.Cipher import ChaCha20
import pathlib
data = pathlib.Path("{attachment}").read_bytes()
print(data[:64].hex())
```

Check whether the same nonce/key pair encrypts two messages, or whether the nonce is derived from a counter.

### 2. Recover the keystream from a known plaintext

```python
from Crypto.Cipher import ChaCha20
key = bytes.fromhex("<key_hex>")
nonce = bytes.fromhex("<nonce_hex>")
c = ChaCha20.new(key=key, nonce=nonce)
ks = c.encrypt(b"\x00" * <length>)
pt = bytes(a ^ b for a, b in zip(<ciphertext>, ks))
print(pt)
```

### 3. Nonce reuse: XOR the two ciphertexts

```python
c1 = bytes.fromhex("<ct1>")
c2 = bytes.fromhex("<ct2>")
x = bytes(a ^ b for a, b in zip(c1, c2))  # = p1 xor p2
print(x)
```

Crib-drag known plaintext to split `p1 xor p2`. For Poly1305, a reused nonce also leaks the one-time key; recover it from two tags and forge.

## Expected

Recovered plaintext, keystream, or a forged authenticated message.
