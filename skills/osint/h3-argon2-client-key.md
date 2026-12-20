---
id: gap-osint-h3-argon2
name: H3 cell + Argon2id client-side key derivation
description: Reproduce a geolocation client's H3 cell and Argon2id key derivation to decrypt share payloads.
category: osint
triggers: [h3, geoguessr, argon2id, client-side crypto, shamir shares, geolocation]
tools: [curl, python3, pycryptodome]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 76
network: true
validation: tested
version: 1.0.0
level: technique
depends_on: [osint-category-overview, challenge-gus-52e00e]
references: [skill:osint-category-overview, skill:challenge-gus-52e00e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
optional_tools: [h3, argon2-cffi]
---
# H3 cell + Argon2id client-side key derivation

## Steps

### 1. Dump the client bundle and read the verifier

```bash
curl -s "http://{target}/app.js" -o "{workspace}/app.js" 2>/dev/null || curl -s "http://{target}/" -o "{workspace}/index.html"
grep -oE 'latLngToCell|argon2|timeCost|memoryCost|parallelism|shamir|share' "{workspace}/app.js" 2>/dev/null | sort -u
```

Record the H3 resolution, salt, Argon2id cost parameters, and share threshold.

### 2. Compute the H3 cell

```python
import h3
lat, lon = <lat>, <lon>
res = 8
cell = h3.latlng_to_cell(lat, lon, res)
print("cell", cell)
```

### 3. Derive the key and decrypt a share

```python
from argon2.low_level import hash_secret_raw, Type
from Crypto.Cipher import AES
cell = "<cell>"
material = (cell + "<challenge_name>").encode()
key = hash_secret_raw(material, b"<salt>", time_cost=3, memory_cost=65536, parallelism=4, hash_len=32, type=Type.ID)
nonce = bytes.fromhex("<nonce_hex>")
ct = bytes.fromhex("<ciphertext_hex>")
tag = bytes.fromhex("<tag_hex>")
print(AES.new(key, AES.MODE_GCM, nonce=nonce).decrypt_and_verify(ct, tag))
```

Use the exact salt/cost values from the bundle; defaults will fail.

### 4. Combine shares

Decrypt each correct location's share and run Shamir reconstruction at the threshold to recover the secret.

## Expected

The reconstructed secret/flag from the decrypted shares.
