---
id: crypto-hash-based-signatures-xmss-lms
name: Hash-based signatures: XMSS, LMS, WOTS+, and SPHINCS+
description: "Implement and attack hash-based signature schemes (XMSS/XMSSMT, LMS/HSS, WOTS+, SPHINCS+): parse parameters, verify signatures, exploit one-time-key reuse, weak salts, or state reuse, and validate in Python."
category: crypto
triggers: ["xmss", "xmssmt", "lms", "hss", "wots", "wots+", "sphincs", "hash-based signature", "one-time signature", "merkle signature"]
tools: ["python3"]
optional_tools: ["python3", "openssl", "sage", "hashlib"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 88
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, crypto-ecc-pairing-postquantum]
references: [skill:crypto-category-overview, skill:crypto-ecc-pairing-postquantum]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.rfc-editor.org/rfc/rfc8391"
source_license: "Reference-documentation"
---
# Hash-based signatures: XMSS, LMS, WOTS+, and SPHINCS+

Use for stateful/stateless hash-based signature challenges, firmware signature artifacts, or RFC 8391/8554 parameter sets.

## Workflow

1. **Identify scheme and parameters.** Check OIDs/headers/keys: XMSS/XMSSMT (`RFC 8391`, OID `0.4.0.127.0.15.1.1.13.*`), LMS/HSS (`RFC 8554`, typecodes, LMOTS/LMS/HSS), SPHINCS+ (`FIPS 205`/SLH-DSA), WOTS+ Winternitz `w`, hash function (SHA-256/SHA-512/SHAKE), tree height `h`, layers `d`, and leaf/index encoding.
2. **Verify signature math.** Implement or inspect hash chain `F`, PRF/keyed hash, checksum, WOTS+ chain lengths, L-tree/tree authentication path, and root recomputation. Check domain separation, salt handling, index bounds, and exact byte/endian conventions against RFC test vectors.
3. **Find weaknesses.** Look for WOTS+/LMS one-time key reuse (same leaf index signs two messages -> reveal chains/signature forgery), weak/short salt or reused randomness, missing checksum, index rollover/wraparound, truncated hashes, improper `randomized` vs `deterministic` signing, and verifier accepting invalid lengths/typecodes.
4. **Exploit.** Recover a valid forged signature or reused-key private component, forge a message/signature for the target, or extract a hidden secret from a weak parameter choice. For SPHINCS+ look for hypertree index reuse, fault leakage, or hash truncation.
5. **Verify.** Verify forged signature with the challenge verifier or decrypt the target payload; record scheme parameters, reused leaf/index, equations, and confirmation output.

## Research basis

- Primary reference: https://www.rfc-editor.org/rfc/rfc8391 (XMSS) and https://www.rfc-editor.org/rfc/rfc8554 (LMS/HSS)
- Secondary reference: https://csrc.nist.gov/pubs/fips/205/final (SLH-DSA/SPHINCS+)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe local probe

```python
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()[:2_000_000] if path.is_file() else b""
lower = data.lower()
terms = [b"xmss", b"lms", b"hss", b"wots", b"sphincs", b"slh-dsa", b"merkle", b"typecode"]
hits = [term.decode() for term in terms if term in lower]
print("artifact:", path.name, "size:", path.stat().st_size if path.is_file() else 0, "hash_sig_signals:", hits)
print("next: identify scheme/parameters, validate signature equations, check leaf/state reuse")
```
