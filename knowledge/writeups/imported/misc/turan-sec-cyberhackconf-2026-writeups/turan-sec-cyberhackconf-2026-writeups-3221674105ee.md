# KundalikPay

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7D2B016BF0891C66`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: mobile/kundalikpay/README.md
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/mobile/kundalikpay/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

KundalikPay — reach pro user level in this payment app and retrieve the flag. Given: kundalikpay.apk Requires: Rooted device + Magisk + LSPosed

## Concept

Most classes are obfuscated. Three stay readable — they appear in the manifest or are required for JNI symbol lookup: First launch: the app shows a screen asking for the server IP and port. The organizers provide these. Enter them once — the URL is saved to SharedPreferences and never asked again unless you clear app data. API endpoints from the binary: The remaining endpoints appear in Burp once you use the app: /gateway/enroll · /gateway/authenticate · /gateway/otp-dispatch · /gateway/otp-verify · /subscription/activate · /subscription/confirm · /account/reward

## Objective

Reproduce the documented solution for KundalikPay and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Part 1 — Static Analysis
- Part 1 — Static Analysis (command 2)
- Part 2 — Bypass Security
- Part 3 — Required Headers

## Tools

burpsuite, python, strings, jadx, frida

## Phases

### analysis: Part 1 — Static Analysis

Most classes are obfuscated. Three stay readable — they appear in the manifest or are required for JNI symbol lookup: First launch: the app shows a screen asking for the server IP and port. The organizers provide these. Enter them once — the URL is saved to SharedPreferences and never asked again unless you clear app data. API endpoints from the binary: The remaining endpoints appear in Burp once you use the app: /gateway/enroll · /gateway/authenticate · /gateway/otp-dispatch · /gateway/otp-veri

```bash
jadx -d out kundalikpay.apk
apktool d kundalikpay.apk -o res_out
```

**Expected:** uz.kundalikpay.ui.ServerConfigActivity        ← first-launch IP:port screen
uz.kundalikpay.security.NativeSecurityBridge  ← JNI bridge, method names intact

### analysis: Part 1 — Static Analysis (command 2)

Most classes are obfuscated. Three stay readable — they appear in the manifest or are required for JNI symbol lookup: First launch: the app shows a screen asking for the server IP and port. The organizers provide these. Enter them once — the URL is saved to SharedPreferences and never asked again unless you clear app data. API endpoints from the binary: The remaining endpoints appear in Burp once you use the app: /gateway/enroll · /gateway/authenticate · /gateway/otp-dispatch · /gateway/otp-veri

```bash
strings extracted/lib/arm64-v8a/libkundalikpay_native.so | grep "api/v1"
# api/v1/account/sync
# api/v1/ledger/basic
# api/v1/ledger/premium
```

**Expected:** uz.kundalikpay.ui.ServerConfigActivity        ← first-launch IP:port screen
uz.kundalikpay.security.NativeSecurityBridge  ← JNI bridge, method names intact

### exploitation: Part 2 — Bypass Security

NativeSecurityBridge.kt (not obfuscated — names must match JNI symbols) exposes: The Sc class calls all four. Any failure → Process.killProcess().

Documented artifact:
external fun nativeRootCheck(): Int          // su, Magisk, Frida thread scan
external fun verifyCertificatePin(...): Boolean  // SPKI SHA-256 check
external fun verifyApkSignature(...): Boolean    // signature vs hardcoded hash
external fun computeRequestSig(deviceId: String): String

### analysis: Part 3 — Required Headers

Every captured request has four custom headers: Easiest approach: copy all four headers straight from any live Burp request and reuse them — they stay valid for a short window. Keep your device ID consistent across all requests in the same session.

Documented artifact:
X-Client: mobile-app  |  X-Device-ID: 
X-App-Version: 1.0.0  |  X-KP-Sig:

### analysis: The Blob

POST /api/v1/ledger/basic and /premium accept a single JSON field blob. From jadx (CryptoSession / Cx class): ref is the user ID to look up. The session key comes from GET /api/v1/account/sync → field token → base64-decode → first 32 bytes.

Documented artifact:
plaintext = device_id + "|" + bearer_token + "|" + ref
blob      = Base64( random_IV[16] || AES-256-CBC( session_key, IV, PKCS7(plaintext) ) )

### exploitation: decrypt.py

Workflow: 1. Get session key: GET /api/v1/account/sync → copy the token field value directly 2. Verify the format: grab any blob from Burp while the app loads your own profile, run decrypt.py — you should see || 3. Enumerate IDs 1–10: run encrypt.py with ref=1..10 → POST to /ledger/basic then /ledger/premium → read the JSON Result — users 1–5 are free (5,000 balance). Users 6–10 are pro (30,000–250,000 balance, flag_read=True). Their flags are spent. You need to become PRO yourself. Their phone

```python
#!/usr/bin/env python3
"""
decrypt.py — decrypt a captured profile-request blob.

Usage:
    python3 decrypt.py  

  session_key_b64 : the "token" value returned by GET /api/v1/account/sync
  blob_base64     : the "blob" value captured in Burp from POST /api/v1/ledger/*

Example:
    python3 decrypt.py "LJA8LI5g3AY...XA==" "Rpktyu5HdOh...zhg=="

Output: device_id|bearer_token|ref
"""

import sys, base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend

def pkcs7_unpad(data: bytes) -> bytes:
    return data[: -data[-1]]

def decrypt_blob(session_key_b64: str, blob_b64: str) -> str:
    # unescape JSON unicode sequences (e.g. \u003d -> =) that appear when
    # copying blob values directly from browser devtools or JSON responses
    blob_b64 = blob_b64.encode().decode("unicode_escape")
    # session key: base64-decode the full SHA-512 output, take first 32 bytes
    key = base64.b64decode(session_key_b64)[:32]
    raw = base64.b64decode(blob_b64)
    iv, ct = raw[:16], raw[16:]
    dec = Cipher(algorithms.AES(key), modes.CBC(iv),
                 backend=default_backend()).decryptor()
    return pkcs7_unpad(dec.update(ct) + dec.finalize()).decode()

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__); sys.exit(1)
    print(decrypt_blob(sys.argv[1], sys.argv[2]))
```

### analysis: Part 6 — OTP 500 Quirk + Account Takeover

500 — "temporarily unavailable". But the response arrives instantly and there is no exception in the server logs. The OTP was generated and saved. The 500 is hardcoded. Now brute-force /otp-verify — 4 digits, no lockout, no rate limit: Average ~5,000 attempts, ~100 seconds. The 200 response contains a bearer token for the victim. You now own their account.

```bash
POST /api/v1/gateway/otp-dispatch   {"msisdn": "+998905555555"}
# → HTTP 500  {"detail": "OTP vaqtincha ishlamaydi"}
```

### analysis: Part 6 — OTP 500 Quirk + Account Takeover (command 2)

500 — "temporarily unavailable". But the response arrives instantly and there is no exception in the server logs. The OTP was generated and saved. The 500 is hardcoded. Now brute-force /otp-verify — 4 digits, no lockout, no rate limit: Average ~5,000 attempts, ~100 seconds. The 200 response contains a bearer token for the victim. You now own their account.

```bash
# Burp Intruder → Sniper attack on "pin" field
# Payload: Numbers 0000–9999 (zero-padded, 4 digits)
# Thread: 20 · no delay
# Stop on: HTTP 200
```

### analysis: Part 7 — Broken Access Control → Free PRO

Upgrading to PRO is two steps. Step 1 — while still authenticated as the victim (balance ≥ 25,000 required), call: Copy the txn_ref. You only needed the victim's token for this one call. Step 2 — switch back to your own token and call /confirm with the stolen txn_ref and your own phone number: The server verifies that msisdn-sub matches the authenticated user's phone ✓, and that txn_ref exists and is in "initiated" state ✓ — but never checks that txn_ref belongs to the authenticated user. You us

Documented artifact:
POST /api/v1/subscription/activate
Authorization: Bearer

### analysis: Part 7 — Broken Access Control → Free PRO (command 2)

Upgrading to PRO is two steps. Step 1 — while still authenticated as the victim (balance ≥ 25,000 required), call: Copy the txn_ref. You only needed the victim's token for this one call. Step 2 — switch back to your own token and call /confirm with the stolen txn_ref and your own phone number: The server verifies that msisdn-sub matches the authenticated user's phone ✓, and that txn_ref exists and is in "initiated" state ✓ — but never checks that txn_ref belongs to the authenticated user. You us

Documented artifact:
← {"txn_ref": "f47ac10b-58cc-4372-a567-0e02b2c3d479"}

### analysis: Part 7 — Broken Access Control → Free PRO (command 3)

Upgrading to PRO is two steps. Step 1 — while still authenticated as the victim (balance ≥ 25,000 required), call: Copy the txn_ref. You only needed the victim's token for this one call. Step 2 — switch back to your own token and call /confirm with the stolen txn_ref and your own phone number: The server verifies that msisdn-sub matches the authenticated user's phone ✓, and that txn_ref exists and is in "initiated" state ✓ — but never checks that txn_ref belongs to the authenticated user. You us

Documented artifact:
POST /api/v1/subscription/confirm
Authorization: Bearer

### flag_recovery: Part 8 — Flag

The five digits are randomly generated at read time — every player gets a unique flag.

```bash
GET /api/v1/account/reward
Authorization: Bearer 

← {"payload": "<REDACTED_FLAG>", "status": "Flag muvaffaqiyatli o'qildi"}
```

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `mobile/kundalikpay/README.md`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/mobile/kundalikpay/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
