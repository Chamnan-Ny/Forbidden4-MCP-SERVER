---
id: crypto-aead-nonce-tag-forgery
name: AEAD, nonce reuse, MAC, and stream cipher forgery
description: "Exploit reused or biased nonces, tag truncation, MAC/length bugs, and stream cipher weaknesses across GCM, CCM, ChaCha20-Poly1305, CBC-MAC, and custom AEADs."
category: crypto
triggers: ["aead", "aes-gcm", "gcm", "nonce reuse", "poly1305", "chacha20", "cbc-mac", "stream cipher", "tag truncation", "aead forgery", "rc4"]
tools: ["python3"]
optional_tools: ["python3", "sage", "openssl"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, gap-crypto-chacha20-poly1305]
references: [skill:crypto-category-overview, skill:gap-crypto-chacha20-poly1305]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# AEAD, nonce reuse, MAC, and stream cipher forgery

Use when a custom protocol exposes encryption/tag oracles, repeated nonces,
truncated tags, or hand-rolled MAC/stream constructions.

## Workflow

1. **Map the scheme**: key/nonce sizes, nonce generation, counter width,
   associated data, tag length, rekeying, and whether encryption and MAC keys
   are derived independently.
2. **Nonce reuse checks**:
   - AES-GCM: two ciphertexts under the same key/nonce leak `H = GHASH` via
     polynomial algebra; recover `H`, then authenticate/decrypt forged blocks.
   - ChaCha20-Poly1305: reused keystream leaks plaintext XOR; Poly1305 nonce
     reuse can reveal key material from two tags.
   - CTR/OFB/CFB: repeated keystream cancels; fixed IV across sessions.
3. **Tag/MAC flaws**: tag truncation, missing AAD coverage, CCM/CBC-MAC length
   extension, bit-flipping in CBC, padding oracle (link to oracle skill), or
   verifier accepting before authentication.
4. **Stream ciphers**: known-plaintext XOR, biased RC4 first bytes, weak PRNG
   keys, state recovery from many outputs.
5. **Build a minimal forge/decrypt script** with known plaintext verification
   and test against the challenge oracle only within budget; record oracle
   responses as evidence.

## Verification

A forged ciphertext must decrypt to the intended plaintext and pass the tag
check without merely crashing the parser. If the oracle is rate-limited,
solve offline algebra first and use a single confirmation query.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["nonce", "iv", "tag", "aad", "gcm", "chacha", "poly1305", "aes", "encrypt", "decrypt", "mac", "counter"]
optional = ["python3", "sage", "openssl"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
