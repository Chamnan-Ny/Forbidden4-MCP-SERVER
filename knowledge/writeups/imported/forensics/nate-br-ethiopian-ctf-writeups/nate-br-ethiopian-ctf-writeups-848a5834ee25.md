# The Ransom — XOR Decryption

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-81595227D6CD2A4F`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Ransom — XOR Decryption.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Ransom%20—%20XOR%20Decryption.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** EACAS
**Difficulty:** 

## Description

We found the attacker's encryption script on the compromised file server. It's the exact tool they used to lock the customer billing database. The encrypted database file was recovered alongside the script. The encryption key appears to be embedded somewhere in the code but the attacker used obfuscation to hide it. Files: artifacts.zip → encrypt_db.py (encryption script), customer_db.enc (encrypted database, 1664 bytes)

## Concept

We found the attacker's encryption script on the compromised file server. It's the exact tool they used to lock the customer billing database. The encrypted database file was recovered alongside the script. The encryption key appears to be embedded somewhere in the code but the attacker used obfuscation to hide it. Files: artifacts.zip → encrypt_db.py (encryption script), customer_db.enc (encrypted database, 1664 bytes)

## Objective

Reproduce the documented solution for The Ransom — XOR Decryption and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 2. Reverse the Key Derivation
- 3. Reverse the XOR Cipher
- 5. Decrypt
- 5. Decrypt (command 2)

## Tools

python, file

## Phases

### analysis: 2. Reverse the Key Derivation

The _derive_session_key function applies iterative MD5 hashing: Result: ae90062283a6d83ff217c1770602a1ed

```python
raw_key = bytes(_SYS_VALIDATION)   # b"T3l3c0m_K3y_2026"
derived = raw_key
for i in range(3):
    h = hashlib.md5()
    h.update(derived)
    h.update(b"cbsc-primary-node-07")
    h.update(struct.pack(">I", i))
    derived = h.digest()
```

### analysis: 3. Reverse the XOR Cipher

The _apply_cipher function XORs each byte with both the key byte and a position-dependent shift:

```python
k = session_key[i % 16]
shift = (i * 7 + 3) & 0xFF
plaintext[i] = ciphertext[i] ^ k ^ shift
```

### exploitation: 5. Decrypt

Output:

```python
import struct, hashlib

_SYS_VALIDATION = [0x54,0x33,0x6C,0x33,0x63,0x30,0x6D,
                   0x5F,0x4B,0x33,0x79,0x5F,0x32,0x30,0x32,0x36]
_SALT = b"cbsc-primary-node-07"

raw_key = bytes(_SYS_VALIDATION)
derived = raw_key
for i in range(3):
    h = hashlib.md5()
    h.update(derived); h.update(_SALT); h.update(struct.pack(">I", i))
    derived = h.digest()

data = open("customer_db.enc","rb").read()
ciphertext = data[32:]  # skip header

result = bytearray(len(ciphertext))
for i in range(len(ciphertext)):
    k = derived[i % 16]
    shift = (i * 7 + 3) & 0xFF
    result[i] = ciphertext[i] ^ k ^ shift

# Strip PKCS7 padding
pad = result[-1]
plaintext = bytes(result[:-pad])

print(plaintext.decode())
```

### exploitation: 5. Decrypt (command 2)

Output:

Documented artifact:
+--------------------------------------------------------------+
|           TELECOM CORP - CUSTOMER BILLING DATABASE           |
|                    CONFIDENTIAL - INTERNAL                   |
+--------------------------------------------------------------+
|  Database: CBSC-PRIMARY                                      |
|  Server:   billing-db-01.telecom-corp.local                  |
|  Records:  5,247,831 customer accounts                       |
|  Last Backup: 2026-06-13 23:45:00 UTC                        |
+--------------------------------------------------------------+
|                                                              |
|  RECOVERY VERIFICATION TOKEN:                                |
|                                                              |
|  [REDACTED]                       |
|                                                              |
+--------------------------------------------------------------+

### flag_recovery: Flag

The attacker obfuscated the key as a byte array labeled "System Validation Token" and added key-stretching via iterative MD5, but the core cipher was a simple XOR — trivially reversible once the key derivation is understood.

**Expected:** [REDACTED]

## Lessons Learned

- Obfuscation ≠ encryption strength: a key hidden in a byte array with MD5 key-stretching still boils down to XOR — reversible with the same script.
- Custom file formats need their headers parsed and skipped before decryption (magic TCDB, version 0x0201, original size field).
- Position-dependent XOR shifts (i * 7 + 3) are deterministic and easily inverted.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Ransom — XOR Decryption.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Ransom%20—%20XOR%20Decryption.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
