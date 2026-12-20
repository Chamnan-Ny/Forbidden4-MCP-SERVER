# free agentic tool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5F70E75D358F2BE4`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: reversing/free-agentic-tool/free-agentic-tool/solve.py
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/free-agentic-tool/free-agentic-tool/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `python_bytecode`
**Platform:** Unknown
**Difficulty:** 

## Description

Solve free-agentic-tool.

Requires pycryptodome (and pyca/cryptography on older pycryptodome).
Usage: python3 free-agentic-tool.py

## Concept

Solve free-agentic-tool.

Requires pycryptodome (and pyca/cryptography on older pycryptodome).
Usage: python3 free-agentic-tool.py

## Objective

Use the documented free agentic tool script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- free agentic tool
- reverse_engineering
- Python

## Tools

python, pycryptodome

## Phases

### analysis: Review the documented script

Solve free-agentic-tool.

Requires pycryptodome (and pyca/cryptography on older pycryptodome).
Usage: python3 free-agentic-tool.py

**Expected:** The script's inputs and assumptions match the target.

### exploitation: free agentic tool

Run the documented free agentic tool script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Solve free-agentic-tool.

Requires pycryptodome (and pyca/cryptography on older pycryptodome).
Usage: python3 free-agentic-tool.py 
"""
import hashlib, io, os, struct, sys, zipfile
from collections import defaultdict
from Crypto.Cipher import AES
try:  # pycryptodome >= 3.20
    from Crypto.PublicKey import ECC
    from Crypto.Protocol.DH import key_agreement, import_x25519_public_key

    def x25519_public(seed):
        return ECC.construct(curve='Curve25519', seed=seed).public_key().export_key(format='raw')

    def x25519_shared(seed, peer):
        priv = ECC.construct(curve='Curve25519', seed=seed)
        return key_agreement(static_priv=priv, static_pub=import_x25519_public_key(peer), kdf=lambda x: x)
except ImportError:  # fallback: pyca/cryptography
    from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey

    def x25519_public(seed):
        return X25519PrivateKey.from_private_bytes(seed).public_key().public_bytes_raw()

    def x25519_shared(seed, peer):
        return X25519PrivateKey.from_private_bytes(seed).exchange(X25519PublicKey.from_public_bytes(peer))
from Crypto.Util.Padding import unpad

H = lambda x: hashlib.sha256(x).digest()
FIELD_KEY = bytes.fromhex('6e1ac4f78b33905ed20f77a94cb821e63d9512da607ecf1b48a3590ce42db673')

def protobuf(b):
    p, result = 0, {}
    def varint():
        nonlocal p
        n = shift = 0
        while True:
            v = b[p]; p += 1
            n |= (v & 127) > 3] = value
    return result

def capture_streams(b):
    p = 0; flows = defaultdict(list)
    while p > 4)*4:]
                    if payload and 50051 in (sp, dp):
                        flows[(ip[12:16], sp, ip[16:20], dp)].append((seq, payload))
        p += size
    result = {}
    for flow, parts in flows.items():
        out = bytearray(); end = None
        for seq, data in sorted(set(parts)):
            if end is None: end = seq
            assert seq  1 else 'free-agentic-tool')
fields = {n: unpad(AES.new(FIELD_KEY, AES.MODE_CBC, c[:16]).decrypt(c[16:]), 16)
          for n, c in blobs.items()}
streams = capture_streams(pcap)
client, server = messages(streams['client']), messages(streams['server'])
username = fields['username.txt'].split(b'\\')[-1]
seed = H(username+b'_'+fields['computer_name.txt'])
assert x25519_public(seed) == client[1][2]
shared = x25519_shared(seed, server[1][2])
sid = server[1][1]; mask = bytes.fromhex('8cf1a7139e02d67f')
key = H(H(bytes(v ^ mask[i%8] for i,v in enumerate(sid)))+H(shared))

def decrypt(nonce, ciphertext):
    return AES.new(key, AES.MODE_GCM, nonce=nonce).decrypt_and_verify(ciphertext[:-16], ciphertext[-16:])

commands = {i: protobuf(decrypt(d[1],d[2])) for i,d in server.items() if isinstance(d.get(1),bytes) and len(d[1]) == 12}
results = {i: protobuf(decrypt(d[3],d[4])) for i,d in client.items() if 3 in d and 4 in d}
password = <REDACTED_SECRET>
ciphertext = results[43][4]
assert ciphertext.startswith(b'Salted__')
derived = hashlib.pbkdf2_hmac('sha256', password, ciphertext[8:16], 200000, 48)
flag = unpad(AES.new(derived[:32],AES.MODE_CBC,derived[32:]).decrypt(ciphertext[16:]),16)
print(flag.decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `reversing/free-agentic-tool/free-agentic-tool/solve.py`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/free-agentic-tool/free-agentic-tool/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
