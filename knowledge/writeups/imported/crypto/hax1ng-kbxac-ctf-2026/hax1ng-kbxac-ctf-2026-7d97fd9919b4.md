# Icarus Enclave

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-876553B812C6285D`
> Repository: hax1ng/kBxAc-CTF-2026
> Original path: crypto/icarus-enclave/README.md
> Source: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/crypto/icarus-enclave/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

A four-stage recovery chain, each stage handing you the key to the next: 1. A Base65536 string hidden in the PNG's Unicode comment decodes to the 16 raw bytes that are the password for the encrypted ZIP. 2. A deliberately faulty RSA-CRT signature lets one gcd factor the modulus and recover the private key. 3. That private key (via HKDF) opens an AES-256-GCM recovery vault. 4. The vault authenticates with SHA-256(secret || message), so a length-extension attack forges a token that is itself the key material for the final AES-GCM decryption. solve.py automates stages 2–5; stage 1 is a quick manual decode described below.

## Concept

Reproduce the documented solution for Icarus Enclave and recover the flag.

## Objective

Reproduce the documented solution for Icarus Enclave and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 4/7 snippets parsed; none executed.

## Indicators

- Stage 1 — Base65536 hidden in the image
- Stage 1 — Base65536 hidden in the image (command 2)
- Stage 1 — Base65536 hidden in the image (command 3)
- Stage 2 — The faulty RSA-CRT signature

## Tools

python, exiftool

## Phases

### analysis: Stage 1 — Base65536 hidden in the image

The archive held IMG_0427.png (a couple of plain teal rectangles — no useful LSB) and a password-protected icarus-enclave.zip. The metadata is the interesting part: Eight very high, unusual Unicode code points → a strong tell for Base65536 (like Base64, but each character carries two bytes instead of six bits). Decoding: Crucially this is the hex display of a 16-byte password — the ZIP password is the raw binary, not the 32-character text: The extracted challenge.json and recovery_vault.json are

```bash
exiftool -a -u -g1 IMG_0427.png
# Comment: \U00020E53\U000253D1\U00009439\U000283BF\U00024559\U00024977\U000241EA\U0000A5F3
```

### analysis: Stage 1 — Base65536 hidden in the image (command 2)

The archive held IMG_0427.png (a couple of plain teal rectangles — no useful LSB) and a password-protected icarus-enclave.zip. The metadata is the interesting part: Eight very high, unusual Unicode code points → a strong tell for Base65536 (like Base64, but each character carries two bytes instead of six bits). Decoding: Crucially this is the hex display of a 16-byte password — the ZIP password is the raw binary, not the 32-character text: The extracted challenge.json and recovery_vault.json are

```javascript
import { decode } from "base65536";
const hidden = String.fromCodePoint(0x20E53,0x253D1,0x09439,0x283BF,0x24559,0x24977,0x241EA,0x0A5F3);
console.log(Buffer.from(decode(hidden)).toString("hex"));   // 5388d1cd395fbffd59bf77c3eabbf36d
```

### analysis: Stage 1 — Base65536 hidden in the image (command 3)

The archive held IMG_0427.png (a couple of plain teal rectangles — no useful LSB) and a password-protected icarus-enclave.zip. The metadata is the interesting part: Eight very high, unusual Unicode code points → a strong tell for Base65536 (like Base64, but each character carries two bytes instead of six bits). Decoding: Crucially this is the hex display of a 16-byte password — the ZIP password is the raw binary, not the 32-character text: The extracted challenge.json and recovery_vault.json are

```python
password = <REDACTED_SECRET>")
# zipfile.ZipFile(...).read(name, pwd=  -> challenge.json, recovery_vault.json, task.txt
```

### analysis: Stage 2 — The faulty RSA-CRT signature

challenge.json labels its algorithm icarus-rsa-crt-fault-v1 and supplies n, e = 65537, a message, a correct signature, and a faulty signature of the same message. RSA-CRT speeds up signing by computing modulo p and q separately and recombining. If a fault corrupts only one half, the faulty signature is correct mod one prime but wrong mod the other — so the difference between the correct and faulty signatures is a multiple of one secret prime, and one gcd factors n: One broken signature leaks the

```python
p = math.gcd(n, correct_sig - faulty_sig)
q = n // p
d = pow(e, -1, (p - 1) * (q - 1))
```

**Expected:** output before releasing it.

### exploitation: Stage 3 — Opening the recovery vault

recovery_vault.json is AES-256-GCM with HKDF-SHA256 key derivation. The input key material is the recovered private exponent d serialised as an unsigned 128-byte big-endian integer: The vault reveals the final authentication mechanism: SHA-256(secret || message) with a 32-byte secret, a known message/tag, and some text to append.

```python
key = HKDF(algorithm=SHA256(), length=32, salt=salt, info=b"icarus-enclave/recovery-v1").derive(d.to_bytes(128, "big"))
vault_plain = AESGCM(key).decrypt(nonce, ciphertext, None)
```

**Expected:** reveals the final authentication mechanism: SHA-256(secret || message) with a 32-byte secret, a known message/tag, and some text to append.

### analysis: Stage 4 — SHA-256 length extension

SHA-256(secret || message) is not a secure MAC. SHA-256's final digest *is* its internal state, so knowing the original message, its tag, and the secret's length lets you continue hashing and forge a valid tag for secret || message || padding || attacker_data — without ever learning the secret. Here the secret is 32 bytes and the message 28 bytes (60 bytes processed before padding). solve.py reimplements the SHA-256 compression function and glue-padding directly (a tool like hash_extender does t

```python
forged_msg, forged_tag = length_extend(orig_tag, orig_msg, append, secret_len=32)
token =  + b"." + forged_tag).rstrip(b"=")
```

### exploitation: Stage 5 — Final decryption

The vault's token format is base64url(forged_message || "." || forged_tag), and that unpadded token is itself the IKM for the last HKDF/AES-GCM:

```python
final_key = HKDF(algorithm=SHA256(), length=32, salt=..., info=b"icarus-enclave/final-v1").derive(token)
flag = AESGCM(final_key).decrypt(final_nonce, final_ciphertext, None)
```

### analysis: Running It

Perform the documented Running It step.

```bash
python3 solve.py
[2] recovered RSA private exponent (1019 bits)
[3] vault key = 79a0563a44ec845ffdd370b4187b64e24a5093436f9819f9aae4c2aa316c909f
[4] forged token = 
[5] FLAG =
```

## Lessons Learned

- Metadata can hold far more than readable text — always check PNG comments / EXIF for odd Unicode (Base65536) or encoded blobs.
- Encoded binary ≠ its printable hex. The ZIP password was 16 raw bytes, not the 32-char hex string.
- RSA-CRT without output verification is fragile: a single faulty signature factors the modulus.
- SHA-256(secret || message) is forgeable by length extension — use HMAC-SHA256 for authentication.
- AES-GCM is strong, but useless if its key is derived from attacker-forgeable material.

## Source

- Repository: `hax1ng/kBxAc-CTF-2026`
- Path: `crypto/icarus-enclave/README.md`
- Commit: `264f7206f9b5b6270bed2cb8b0ce64cc647984f5`
- URL: https://github.com/hax1ng/kBxAc-CTF-2026/blob/264f7206f9b5b6270bed2cb8b0ce64cc647984f5/crypto/icarus-enclave/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
