# Audit Log — HackCTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-73C86A81F8686901`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Audit_log_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Audit_log_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** s with ECDSA over secp256k1. Two fw-prod signatures reused the same nonce k, exposing the same r. From the two signatures:
**Difficulty:** 

## Description

Three services (fw-prod, telemetry, ota-cdn) sign JSON events with ECDSA over secp256k1. Two fw-prod signatures reused the same nonce k, exposing the same r. From the two signatures: The recovered d reproduces the published fw-prod public key, confirming it is correct. The sealed blob is then decrypted with: Recovered private key: Final flag:

## Concept

Reproduce the documented solution for Audit Log — HackCTF Writeup and recover the flag.

## Objective

Reproduce the documented solution for Audit Log — HackCTF Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- 1. TL;DR
- 1. TL;DR (command 2)
- 1. TL;DR (command 3)
- 2. Challenge Artifacts

## Tools

python, file

## Phases

### analysis: 1. TL;DR

Three services (fw-prod, telemetry, ota-cdn) sign JSON events with ECDSA over secp256k1. Two fw-prod signatures reused the same nonce k, exposing the same r. From the two signatures: The recovered d reproduces the published fw-prod public key, confirming it is correct. The sealed blob is then decrypted with: Recovered private key: Final flag:

Documented artifact:
k = (z1 - z2) / (s1 - s2) mod n
d = (s1 * k - z1) / r mod n

**Expected:** 15770836630998876809320045031180303963064800215727080558172892102528819779650

### analysis: 1. TL;DR (command 2)

Three services (fw-prod, telemetry, ota-cdn) sign JSON events with ECDSA over secp256k1. Two fw-prod signatures reused the same nonce k, exposing the same r. From the two signatures: The recovered d reproduces the published fw-prod public key, confirming it is correct. The sealed blob is then decrypted with: Recovered private key: Final flag:

Documented artifact:
key = SHA256(b"fw-prod-seal-" + str(d).encode())
ks  = SHA256(key + counter_be32)   # counter = 0, 1, 2, ...
pt  = ct XOR ks

**Expected:** 15770836630998876809320045031180303963064800215727080558172892102528819779650

### analysis: 1. TL;DR (command 3)

Three services (fw-prod, telemetry, ota-cdn) sign JSON events with ECDSA over secp256k1. Two fw-prod signatures reused the same nonce k, exposing the same r. From the two signatures: The recovered d reproduces the published fw-prod public key, confirming it is correct. The sealed blob is then decrypted with: Recovered private key: Final flag:

Documented artifact:

**Expected:** 15770836630998876809320045031180303963064800215727080558172892102528819779650

### analysis: 2. Challenge Artifacts

Two files were provided:

**Expected:** Audit_log/
├── audit.log.jsonl     # 11 signed JSONL events, ~4 KB
└── release.sealed      # sealed release blob + encryption format notes

### analysis: 2.1 `release.sealed`

The file is not a standard sealed-box format. It is a custom XOR stream: 1. Derive a 32-byte symmetric key from the decimal string representation of the ECDSA private key d. 2. Build a keystream by hashing key || counter where the counter is a 32-bit big-endian integer starting at 0. 3. XOR the ciphertext with the keystream. So the whole challenge reduces to one thing: recover d.

**Expected:** # sealed by fw-prod signing service
# key  = SHA256(b'fw-prod-seal-' + str(d).encode()), d = fw-prod ECDSA private key
# ks   = SHA256(key + counter_be32), counter from 0; flag = ct XOR ks
ciphertext_hex: 7b0df4b443574678cf2c851bd67e284d1f584a88ee0f0c8dfb26c0ea70ae252063aa717786

### analysis: 2.2 `audit.log.jsonl`

Each line is a JSON object: Notes: pubkey is an uncompressed secp256k1 point: 0x04 || X(32) || Y(32). msg is a JSON string, and the string itself is what gets hashed. sig is base64(r || s), with both r and s encoded as 32-byte big-endian integers. z = SHA256(msg) mod n. The log contains 11 events from three signers:

Documented artifact:
{
  "ts": 1726000000,
  "signer": "fw-prod",
  "pubkey": "0489ee2a...5478b0",
  "msg": "{\"action\":\"sign\",\"artifact\":\"fw-2.4.1.img\"}",
  "sig": "t+gm85Gd...xQOI0A==",
  "alg": "ecdsa-secp256k1-sha256"
}

### analysis: 3. ECDSA Background

For secp256k1: A signature (r, s) over message hash z with private key d and nonce k: Equivalently: The critical property: if the same k is used for two different messages, r is identical in both signatures. That leaks the nonce and therefore the private key.

Documented artifact:
n = FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
p = FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F

### analysis: 3. ECDSA Background (command 2)

For secp256k1: A signature (r, s) over message hash z with private key d and nonce k: Equivalently: The critical property: if the same k is used for two different messages, r is identical in both signatures. That leaks the nonce and therefore the private key.

Documented artifact:
R = k * G
r = R.x mod n
s = k^-1 * (z + r*d) mod n

### analysis: 3. ECDSA Background (command 3)

For secp256k1: A signature (r, s) over message hash z with private key d and nonce k: Equivalently: The critical property: if the same k is used for two different messages, r is identical in both signatures. That leaks the nonce and therefore the private key.

Documented artifact:
s * k = z + r*d  (mod n)

### exploitation: 4. Step 1 — Parsing and Decoding the Log

First, load every JSONL line and decode each signature into r and s: Then compute the message hash: Important: use row["msg"] directly, not json.dumps(row["msg"]). The quoted/escaped form would hash differently.

```python
import json, base64

rows = [json.loads(line) for line in open("audit.log.jsonl")]
for row in rows:
    raw = base64.b64decode(row["sig"])
    row["r"] = int.from_bytes(raw[:32], "big")
    row["s"] = int.from_bytes(raw[32:], "big")
```

### exploitation: 4. Step 1 — Parsing and Decoding the Log (command 2)

First, load every JSONL line and decode each signature into r and s: Then compute the message hash: Important: use row["msg"] directly, not json.dumps(row["msg"]). The quoted/escaped form would hash differently.

```python
import hashlib

n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
for row in rows:
    row["z"] = int.from_bytes(
        hashlib.sha256(row["msg"].encode()).digest(), "big"
    ) % n
```

### analysis: 5.1 Reused `r` inside `fw-prod`

The fw-2.4.2.img and fw-2.5.0.img signatures share the exact same r: This is the direct path to fw-prod's private key.

Documented artifact:
ts = 1726000058  msg = {"action":"sign","artifact":"fw-2.4.2.img"}
r  = 0xe0e519fe1b2f148efd7f942db8087a07e65d9b1a98889e873ca987ed19b051b0
s  = 0x7d2782d75609889ef5d7af2ac95e024a96943cfdee98a4d65e7fb8ea38d27802
z  = 0x572dc11a6d539994b22026a38b17508ca666e71bab3315f20b56291ff6d0f5d9

ts = 1726000295  msg = {"action":"sign","artifact":"fw-2.5.0.img"}
r  = 0xe0e519fe1b2f148efd7f942db8087a07e65d9b1a98889e873ca987ed19b051b0
s  = 0xf70da42c61bda4c039f230cfad1074b1605bdca20b21f99c08555c94cd78fea4
z  = 0xeabe84fea1da8c7058d7a487dc5fe528fc430a5339de29162e3d9d8afb000a87

## Lessons Learned

- A repeated r means a repeated nonce k, not a repeated private key formula.
- The first equation gives k; d requires a second substitution.
- Always verify a recovered key against the published public key.
- The failed check caught the algebra bug early.
- Use a control test before chasing encoding issues.
- Verifying all 11 signatures against their own public keys ruled out message-format problems.

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Audit_log_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Audit_log_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
