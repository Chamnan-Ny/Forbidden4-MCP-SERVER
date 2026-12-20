# CTF Forensics - Linux and Application Forensics - Browser Credential Decryption

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1A5E6B15ED8BF8E2`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#browser-credential-decryption
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Chrome/Edge Login Data decryption (requires master_key.txt): Master key extraction from Local State:

## Concept

Apply the documented Browser Credential Decryption technique when a challenge shows the same pattern.

## Objective

Apply the documented Browser Credential Decryption technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Chrome/Edge Login Data decryption (requires master_key.txt): Master key extraction from Local State:
- Browser Credential Decryption

## Tools

python, file, pycryptodome

## Phases

### analysis: Recognize Browser Credential Decryption

Chrome/Edge Login Data decryption (requires master_key.txt): Master key extraction from Local State:

### exploitation: Browser Credential Decryption

Apply the documented browser credential decryption technique with challenge-specific parameters and inspect the result.

```python
from Crypto.Cipher import AES
import sqlite3, json, base64

# Load master key (from Local State file, DPAPI-protected)
with open('master_key.txt', 'rb') as f:
    master_key = f.read()

conn = sqlite3.connect('Login Data')
cursor = conn.cursor()
cursor.execute('SELECT origin_url, username_value, password_value FROM logins')
for url, user, encrypted_pw in cursor.fetchall():
    # v10/v11 prefix = AES-GCM encrypted
    nonce = encrypted_pw[3:15]
    ciphertext = encrypted_pw[15:-16]
    tag = encrypted_pw[-16:]
    cipher = AES.new(master_key, AES.MODE_GCM, nonce=nonce)
    password = , tag)
    print(f"{url}: {user}:{password.decode()}")
```

### analysis: Browser Credential Decryption (implementation 2)

Apply the documented browser credential decryption technique with challenge-specific parameters and inspect the result.

```python
import json, base64
with open('Local State', 'r') as f:
    local_state = json.load(f)
encrypted_key = base64.b64decode(local_state['os_crypt']['encrypted_key'])
# Remove DPAPI prefix (5 bytes "DPAPI")
encrypted_key = encrypted_key[5:]
# On Windows: CryptUnprotectData to get master_key
# In CTF: master_key may be provided separately
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#browser-credential-decryption

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
