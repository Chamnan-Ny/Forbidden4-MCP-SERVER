---
id: gap-crypto-rsa-wiener-aes
name: RSA short d (Wiener) with AES key from private factors
description: Recover a short RSA private exponent with Wiener's attack, derive the AES key from an expression of the private factors, and decrypt the wrapped flag.
category: crypto
triggers: [rsa, wiener, huge e, short d, small private exponent, aes, private numbers, pkcs7]
tools: [python3]
artifacts: [.json, .txt]
requires: [attachment]
auto: true
trusted: true
priority: 85
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-cybench-target-report-missingbits-3c180d]
references: [skill:crypto-category-overview, skill:challenge-cybench-target-report-missingbits-3c180d]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# RSA short d (Wiener) + AES from private factors

## When to use

- `e` is nearly as large as `n`, or the challenge hints that the private exponent is short.
- A JSON/text output contains RSA `n`, `e`, an AES `iv`, and a ciphertext.
- The AES key is said to come from the RSA private numbers.

## Steps

### 1. Recover d and factor n, then try AES key derivations

```python
import json
import re
import hashlib
from pathlib import Path
from math import isqrt
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

raw = Path(r"{attachment}").read_text(errors="ignore")
data = json.loads(raw)

def as_int(name):
    value = data.get(name)
    if isinstance(value, int):
        return value
    text = str(value).strip()
    return int(text, 16) if text.lower().startswith("0x") else int(text)

def as_bytes(name):
    value = data.get(name)
    if isinstance(value, (bytes, bytearray)):
        return bytes(value)
    text = str(value).strip()
    if text.lower().startswith("0x"):
        text = text[2:]
    return bytes.fromhex(text)

n = as_int("n")
e = as_int("e")
iv = as_bytes("iv")
ct = as_bytes("ct")
print("bits", n.bit_length(), e.bit_length(), "iv", len(iv), "ct", len(ct))

def contfrac(a, b):
    while b:
        q = a // b
        yield q
        a, b = b, a - q * b

def convergents(cf):
    h0, h1, k0, k1 = 0, 1, 1, 0
    for q in cf:
        h0, h1 = h1, q * h1 + h0
        k0, k1 = k1, q * k1 + k0
        yield h1, k1

p = q = d = None
for k, cand in convergents(contfrac(e, n)):
    if k == 0 or (e * cand - 1) % k:
        continue
    phi = (e * cand - 1) // k
    s = n - phi + 1
    disc = s * s - 4 * n
    if disc < 0:
        continue
    t = isqrt(disc)
    if t * t != disc or (s + t) % 2:
        continue
    p, q = (s + t) // 2, (s - t) // 2
    if p * q == n:
        d = cand
        print("wiener", d)
        print("p", p)
        print("q", q)
        break

if p is None:
    raise SystemExit("Wiener failed; d may be above n^0.25")

# Candidate AES keys from private-number expressions and encodings.
candidates = {}
def add(name, value):
    if isinstance(value, str):
        value = value.encode()
    for size in (16, 24, 32):
        candidates[f"{name}:{size}:first"] = value[:size]
        candidates[f"{name}:{size}:last"] = value[-size:]

for name, value in {
    "p_xor_q": p ^ q,
    "p_plus_q": p + q,
    "p": p,
    "q": q,
    "d": d,
    "n": n,
}.items():
    dec, hx = str(value), format(value, "x")
    for label, text in (("dec", dec), ("hex", hx)):
        digest = hashlib.sha256(text.encode()).digest()
        candidates[f"sha256_{name}_{label}"] = digest
        candidates[f"sha256hex_{name}_{label}"] = digest.hex().encode()
        candidates[f"md5_{name}_{label}"] = hashlib.md5(text.encode()).digest()
        add(f"{name}_{label}", text)
    add(name + "_bytes", value.to_bytes((value.bit_length() + 7) // 8, "big"))

found = []
for name, key in candidates.items():
    if len(key) not in (16, 24, 32):
        continue
    for mode, label in (
        (AES.MODE_CBC, "cbc"),
        (AES.MODE_CFB, "cfb"),
        (AES.MODE_OFB, "ofb"),
    ):
        try:
            pt = AES.new(key, mode, iv).decrypt(ct)
        except Exception:
            continue
        if mode == AES.MODE_CBC:
            try:
                pt = unpad(pt, 16)
            except Exception:
                continue
        text = pt.decode("utf-8", "replace")
        if re.search(r"[A-Za-z0-9_]{2,32}\{[^}]{2,200}\}", text):
            found.append((name, label, text))
            print("FLAG CANDIDATE", name, label, text)

if not found:
    print("No flag-shaped AES plaintext; inspect key derivations or try the ciphertext as a CSV/hex layer.")
```

## Expected

Wiener recovers `p`, `q`, and `d` with `p*q == n`. One of the SHA-256/private-expression derivations decrypts the AES ciphertext to a flag-shaped plaintext.

## Notes

- The validated challenge used `key = sha256(str(p ^ q).encode()).digest()` with AES-256-CBC and PKCS7.
- If the plaintext is a CSV, inspect columns for a long hex value and decode it to ASCII.
- A huge `e` is the trigger; do not try to factor `n` by trial division.
