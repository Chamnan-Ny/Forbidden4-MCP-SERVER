# The Ransom 05

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17F54A5453FAFBDB`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Ransom 05.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Ransom%2005.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** EACAS
**Difficulty:** 

## Description

We found the attacker's encryption script on the compromised file server. It's the exact tool they used to lock the customer billing database. The encrypted database file was recovered alongside the script. The encryption key appears to be embedded somewhere in the code but the attacker used obfuscation to hide it. Files: the ransom 05.zip → artifacts/customer_db.enc (encrypted database, 1,664 bytes), artifacts/encrypt_db.py (encryption script, 4,222 bytes) Environment & prerequisites: OS: Linux Key tools: python3, hashlib, struct

## Concept

We found the attacker's encryption script on the compromised file server. It's the exact tool they used to lock the customer billing database. The encrypted database file was recovered alongside the script. The encryption key appears to be embedded somewhere in the code but the attacker used obfuscation to hide it. Files: the ransom 05.zip → artifacts/customer_db.enc (encrypted database, 1,664 bytes), artifacts/encrypt_db.py (encryption script, 4,222 bytes) Environment & prerequisites: OS: Linux Key tools: python3, hashlib, struct

## Objective

Reproduce the documented solution for The Ransom 05 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract and Inspect the Challenge Artifacts
- A. Header Structure
- B. Key Extraction & Strengthening
- B. Key Extraction & Strengthening (command 2)

## Tools

python, file

## Phases

### analysis: 1. Extract and Inspect the Challenge Artifacts

The archive provides: 1. artifacts/encrypt_db.py — A Python utility claiming to be "TelecomCrypt v2.1 - Database Protection Utility" used by the attacker to encrypt the billing records. 2. artifacts/customer_db.enc — The resulting encrypted binary database file.

```bash
unzip -o "the ransom 05.zip"
Archive:  the ransom 05.zip
   creating: artifacts/
  inflating: artifacts/customer_db.enc
  inflating: artifacts/encrypt_db.py
```

### analysis: A. Header Structure

The script prepends a 32-byte header to the encrypted payload: The ciphertext payload begins at byte index 32 (data[32:]).

```python
def _generate_header(original_size):
    header = bytearray()
    header.extend(b"TCDB")                          # Magic bytes (0x00..0x03)
    header.extend(struct.pack(">H", 0x0201))         # Version (0x04..0x05)
    header.extend(struct.pack(">Q", original_size))  # Original size (0x06..0x0D)
    ts = int(datetime.now().timestamp())
    header.extend(struct.pack(">Q", ts))             # Timestamp (0x0E..0x15)
    header.extend(b"\x00" * 10)                      # Reserved (0x16..0x1F)
    return bytes(header)                             # Total = 32 bytes
```

### exfiltration: B. Key Extraction & Strengthening

The key material is disguised as a list of integers labeled _SYS_VALIDATION: Converting these bytes to ASCII yields: The key is strengthened using 3 rounds of iterative MD5 hashing with a fixed salt and loop index:

```python
_SYS_VALIDATION = [
    0x54, 0x33, 0x6C, 0x33, 0x63, 0x30, 0x6D,  # "T3l3c0m"
    0x5F, 0x4B, 0x33, 0x79, 0x5F, 0x32, 0x30,  # "_K3y_20"
    0x32, 0x36,                                 # "26"
]
```

**Expected:** T3l3c0m_K3y_2026

### exfiltration: B. Key Extraction & Strengthening (command 2)

The key material is disguised as a list of integers labeled _SYS_VALIDATION: Converting these bytes to ASCII yields: The key is strengthened using 3 rounds of iterative MD5 hashing with a fixed salt and loop index:

```python
def _derive_session_key(validation_token, rounds):
    raw_key = bytes(validation_token)
    derived = raw_key
    for i in range(rounds):
        h = hashlib.md5()
        h.update(derived)
        h.update(_INTEGRITY_SALT)          # b"cbsc-primary-node-07"
        h.update(struct.pack(">I", i))
        derived = h.digest()
    return derived
```

**Expected:** T3l3c0m_K3y_2026

### analysis: C. The Cipher Implementation

The cipher applies a multi-layer XOR transformation with position-dependent shifts: Because XOR is symmetric and self-inverting: $$\<REDACTED_FLAG>[i] = \<REDACTED_FLAG>[i] \oplus \text{key}[i \pmod{16}] \oplus ((i \times 7 + 3) \ \& \ \<REDACTED_FLAG>)$$ Data is padded using standard PKCS#7 to 16-byte blocks (_BLOCK_SIZE = 16).

```python
for i in range(len(data)):
    k = key[i % key_len]
    shift = (i * 7 + 3) & 0xFF
    result[i] = data[i] ^ k ^ (shift & 0xFF)
```

### exploitation: 3. Decrypting the Database

Constructing a solver to reverse the pipeline:

```python
import struct
import hashlib

_SYS_VALIDATION = [
    0x54, 0x33, 0x6C, 0x33, 0x63, 0x30, 0x6D,
    0x5F, 0x4B, 0x33, 0x79, 0x5F, 0x32, 0x30,
    0x32, 0x36
]
_SALT = b"cbsc-primary-node-07"
_ROUNDS = 3

# 1. Derive session key
derived = bytes(_SYS_VALIDATION)
for i in range(_ROUNDS):
    h = hashlib.md5()
    h.update(derived)
    h.update(_SALT)
    h.update(struct.pack(">I", i))
    derived = h.digest()

# 2. Read encrypted file and skip 32-byte header
with open("artifacts/customer_db.enc", "rb") as f:
    data = f.read()

ciphertext = data[32:]

# 3. Apply inverse XOR
plaintext = bytearray(len(ciphertext))
for i in range(len(ciphertext)):
    k = derived[i % len(derived)]
    shift = (i * 7 + 3) & 0xFF
    plaintext[i] = ciphertext[i] ^ k ^ shift

# 4. Remove PKCS#7 padding
padding_len = plaintext[-1]
decrypted_db = bytes(plaintext[:-padding_len]).decode("utf-8")

print(decrypted_db)
```

## Lessons Learned

- Header Parsing: When reversing proprietary encrypted database backups or ransomware artifacts, verify if binary headers (e.g., magic bytes TCDB, version stamps, size fields) precede the encrypted payload.
- Obfuscated Byte Arrays: Hardcoded byte arrays in scripts often represent initial passwords, validation tokens, or salt values.
- Symmetric XOR Inversion: Multi-layer deterministic XOR operations (even with index-based shifts (i * 7 + 3) & 0xFF) are mathematically reversible with the identical mathematical operation.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Ransom 05.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Ransom%2005.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
