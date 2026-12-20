---
id: huntress-ctf-2025-day-13-i-forgot
name: Huntress CTF 2025 — Day 13: I Forgot
description: > **Platform Name**: CTF Challenge > **Category**: #Forensics #Cryptography #Memory > **Difficulty**: Hard > **Date**: October 14, 2025 > **Author**: Joe Lipinski --- ## Table of Contents 1. Introduction 2. Setup 3. Reconnaissance 4. Enumeration 5. Exploitation 6. Post-Exploitation/Flag 7. Lessons Learned 8. References --- ## Introduction **Objective:** Analyze a Windows memory dump to extract encryption keys and decrypt an encrypted flag file. This challenge combines memory forensics, cryptographic analysis, and reverse engineering skills. **Description:** The challenge provides three files: 
category: forensics
triggers: [huntress ctf 2025 day 13 i forgot, table of contents, introduction, setup, reconnaissance, initial file analysis, memory dump analysis optional - using volatility3, enumeration, step 1 search memory strings for encryption clues, huntress]
tools: [Volatility]
artifacts: [.txt, .zip, .pem]
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: forensics-tech-day-13-b715d3dd
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Huntress CTF 2025 — Day 13: I Forgot

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `forensics-tech-day-13-b715d3dd.json` (`TECH-7312AFE6E0413A07`)
**Source validation:** `imported`

## When to use

- Huntress CTF 2025 — Day 13: I Forgot
- Table of Contents
- Introduction
- Setup
- Reconnaissance
- Initial File Analysis
- Memory Dump Analysis (Optional - Using Volatility3)
- Enumeration
- Step 1: Search Memory Strings for Encryption Clues

## Steps

### 1. Table of Contents

1. Introduction 2. Setup 3. Reconnaissance 4. Enumeration 5. Exploitation 6. Post-Exploitation/Flag 7. Lessons Learned 8. References ---

**Expected:** Produce the intermediate result or answer described here.

### 2. Introduction

**Objective:** Analyze a Windows memory dump to extract encryption keys and decrypt an encrypted flag file. This challenge combines memory forensics, cryptographic analysis, and reverse engineering skills. **Description:** The challenge provides three files: - `memdump.dmp` - A Windows 10 memory dump (captured 2025-09-28 04:42:02 UTC) - `flag.enc` - An encrypted file containing the flag (208 bytes) - `memory_strings.txt` - Pre-extracted strings from the memory dump The goal is to find the decryption key hidden in the memory dump and decrypt the flag file. ---

**Expected:** Produce the intermediate result or answer described here.

### 3. Setup

- **Operating System:** macOS (any Unix-like system with Python 3) - **Tools Used:** - #Volatility3 (memory forensics framework) - #Python3 with PyCryptodome library - #OpenSSL (cryptographic operations) - Standard Unix utilities: `strings`, `grep`, `hexdump` - **Files Provided:** - `memdump.dmp` (Windows memory dump) - `flag.enc` (encrypted flag file) - `memory_strings.txt` (1.7M lines) ---

```python
# Install required Python libraries
pip install pycryptodome

# Verify Volatility3 is available (if using)
vol --version
```

**Expected:** Produce the intermediate result or answer described here.

### 4. Initial File Analysis

First, examine the provided files to understand what we're working with: **Key Observations:** - `flag.enc` is 208 bytes of binary data - Starts with bytes: `47 03 54 30 61 ad 8b 4f...` - No obvious file signature or header

```python
# Check file sizes and types
ls -lh
file memdump.dmp flag.enc

# Examine the encrypted flag file
hexdump -C flag.enc | head -20
```

**Expected:** Produce the intermediate result or answer described here.

### 5. Memory Dump Analysis (Optional - Using Volatility3)

If you have Volatility3 available, you can analyze the memory dump: **Findings:** - **Windows 10 Build 26100** - **BackupHelper.exe** (PID 2132) - Suspicious encryption-related process - **PowerShell** (PID 5920) - Likely ran the BackupHelper program ---

```python
# Identify the OS profile
vol -f memdump.dmp windows.info

# List running processes
vol -f memdump.dmp windows.pslist
```

**Expected:** Produce the intermediate result or answer described here.

### 6. Step 1: Search Memory Strings for Encryption Clues

The provided `memory_strings.txt` file contains all strings extracted from the memory dump. Search for encryption-related keywords: **Key Discoveries:** 1. References to `BackupHelper.exe` and `BackupHelper.cs` 2. Mentions of `DECRYPT_PRIVATE_KEY.zip` 3. Log messages: "BackupHelper started: 2025-09-28T04:41:52.5463814Z" 4. Evidence of AES-CTR encryption: `;varoutput=aes.ctr.decrypt`

```python
# Look for encryption-related strings
grep -i "encrypt\|decrypt\|key\|aes\|rsa" memory_strings.txt | head -50

# Search for file references
grep -i "flag\|backup\|helper" memory_strings.txt | head -30
```

**Expected:** Produce the intermediate result or answer described here.

### 7. Step 2: Extract ZIP Archive from Memory

The memory strings revealed a ZIP file containing decryption keys. Search for the ZIP file signature in the memory dump: Create a Python script to extract the ZIP file: **Results:** - ZIP file found at offset `0x00004000` - Extracted 1938 bytes to `DECRYPT_PRIVATE_KEY.zip` - ZIP is password-protected

```python
# Dump the BackupHelper process memory (if using Volatility)
vol -f memdump.dmp windows.memmap --pid 2132 --dump

# Search for ZIP signature in the dumped memory
grep -abo "PK" pid.2132.dmp | head -20

#!/usr/bin/env python3

# Read the process memory dump
with open('pid.2132.dmp', 'rb') as f:
    data = f.read()

# Find ZIP file signature (PK)
pk_offset = data.find(b'PK\x03\x04')
print(f"Found ZIP at offset: <REDACTED_FLAG>")

# ZIP files end with "PK\x05\x06" (end of central directory)
end_offset = data.find(b'PK\x05\x06', pk_offset)
if end_offset != -1:
    # Include the end-of-central-directory record (22 bytes minimum)
    end_offset += 22
    
    zip_data = data[pk_offset:end_offset]
    
    with open('DECRYPT_PRIVATE_KEY.zip', 'wb') as out:
        out.write(zip_data)
    
    print(f"Extracted {len(zip_data)} bytes to DECRYPT_PRIVATE_KEY.zip")
```

**Expected:** Produce the intermediate result or answer described here.

### 8. Step 3: Find ZIP Password

Search the memory strings for the ZIP password=<REDACTED_SECRET> Found:** `ePDaACdOCwaMiYDG` **ZIP Contents:** - `private.pem` - RSA private key (1708 bytes) - `key.enc` - RSA-encrypted symmetric key material (256 bytes) ---

```python
# The ZIP password is likely stored in memory near the ZIP file reference
grep -B 5 -A 5 "DECRYPT_PRIVATE_KEY" memory_strings.txt

# Search for password patterns (alphanumeric strings)
grep -E '^[a-zA-Z0-9]{16}$' memory_strings.txt | head -20

# Extract ZIP contents
unzip -P ePDaACdOCwaMiYDG DECRYPT_PRIVATE_KEY.zip
```

**Expected:** Produce the intermediate result or answer described here.

### 9. Step 1: Decrypt the RSA-Encrypted Key

The `key.enc` file contains symmetric key material encrypted with RSA. Try decrypting it: **Critical Insight:** The 44-byte result (32+12) is a red flag. Standard AES modes use: - **CBC:** 16-byte IV - **GCM:** 12-byte nonce + 16-byte tag - **CTR:** 8 or 16-byte nonce The correct approach uses **RSA-OAEP padding**: **Results:** - **48 bytes** decrypted successfully - Format: 32-byte AES-256 key + 16-byte IV - Key: `289ea58a38549d5faf7a97a6dd19cdf2ddc0496a8a64f99a77c643529c94b804` - IV: `2c6a55b0a89141056517687a977305d6`

```python
# First attempt: PKCS1 padding (WRONG - but commonly tried first)
openssl pkeyutl -decrypt -inkey private.pem -in key.enc \
    -out key_pkcs1.bin -pkeyopt rsa_padding_mode:pkcs1

hexdump -C key_pkcs1.bin
# Result: 44 bytes (32-byte key + 12-byte nonce)
# This is INCORRECT - 12 bytes is unusual for standard AES modes

# Correct decryption: OAEP padding
openssl pkeyutl -decrypt -inkey private.pem -in key.enc \
    -out key_oaep.bin -pkeyopt rsa_padding_mode:oaep

hexdump -C key_oaep.bin
```

**Expected:** Produce the intermediate result or answer described here.

### 10. Step 2: Decrypt the Flag File

Now that we have the correct key material (32-byte key + 16-byte IV), decrypt the flag: **Alternative: Using OpenSSL** ---

```python
#!/usr/bin/env python3
from Crypto.Cipher import AES

# Read the OAEP-decrypted key material
with open('key_oaep.bin', 'rb') as f:
    data = f.read()

key = data[:32]  # 32 bytes for AES-256
iv = data[32:]   # 16 bytes for CBC mode

print(f"Key (32 bytes): {key.hex()}")
print(f"IV (16 bytes): {iv.hex()}")

# Read the encrypted flag
with open('flag.enc', 'rb') as f:
    encrypted_data = f.read()

# Decrypt using AES-256-CBC
cipher = AES.new(key, AES.MODE_CBC, iv=iv)
decrypted = cipher.decrypt(encrypted_data)

# Remove PKCS7 padding
pad_len = decrypted[-1]
if pad_len <= 16 and pad_len > 0:
    unpadded = decrypted[:-pad_len]
    result = unpadded.decode('utf-8')
    print("\n" + "="*70)
    print("SUCCESS!")
    print("="*70)
    print(result)

# Extract key and IV to separate files
dd if=key_oaep.bin of=aes_key.bin bs=1 count=32
dd if=key_oaep.bin of=aes_iv.bin bs=1 skip=32 count=16

# Decrypt using OpenSSL
openssl enc -d -aes-256-cbc -in flag.enc -out flag.txt \
    -K $(xxd -p -c 32 aes_key.bin) \
    -iv $(xxd -p -c 16 aes_iv.bin)

cat flag.txt
```

**Expected:** Produce the intermediate result or answer described here.

## Placeholders to review

`ZIP`, `REDACTED_FLAG`, `DECRYPT_PRIVATE_KEY`, `PKCS1`, `WRONG`, `INCORRECT`, `OAEP`, `CBC`, `MODE_CBC`, `PKCS7`, `SUCCESS`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
