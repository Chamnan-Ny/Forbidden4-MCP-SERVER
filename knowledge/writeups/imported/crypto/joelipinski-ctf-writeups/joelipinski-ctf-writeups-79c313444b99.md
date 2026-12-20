# I Forgot

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9BD4ACF85E8AEEC9`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/Huntress '25/Day 13/🔍 I Forgot.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Huntress%20'25/Day%2013/🔍%20I%20Forgot.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Reconnaissance 4. Enumeration 5. Exploitation 6. Post-Exploitation/Flag 7. Lessons Learned 8. References

## Concept

First, examine the provided files to understand what we're working with: Key Observations: flag.enc is 208 bytes of binary data Starts with bytes: 47 03 54 30 61 ad 8b 4f... No obvious file signature or header

## Objective

Reproduce the documented solution for I Forgot and recover the flag.

## Prerequisites

- Operating System: macOS (any Unix-like system with Python 3) Tools Used: Volatility3 (memory forensics framework) Python3 with PyCryptodome library OpenSSL (cryptographic operations) Standard Unix utilities: strings, grep, hexdump Files Provided: memdump.dmp (Windows memory dump) flag.enc (encrypted flag file) memory_strings.txt (1.7M lines) Install: pip install pycryptodome

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- RSA Padding Schemes:
- PKCS#1 v1.5: https://datatracker.ietf.org/doc/html/rfc2313
- OAEP: https://datatracker.ietf.org/doc/html/rfc2437
- AES Modes of Operation:
- NIST SP 800-38A: https://csrc.nist.gov/publications/detail/sp/800-38a/final
- Memory Forensics:
- "The Art of Memory Forensics" by Michael Hale Ligh et al.

## Tools

python, strings, file, binwalk, volatility, openssl, pycryptodome

## Phases

### analysis: Initial File Analysis

First, examine the provided files to understand what we're working with: Key Observations: flag.enc is 208 bytes of binary data Starts with bytes: 47 03 54 30 61 ad 8b 4f... No obvious file signature or header

```bash
# Check file sizes and types
ls -lh
file memdump.dmp flag.enc

# Examine the encrypted flag file
hexdump -C flag.enc | head -20
```

### analysis: Memory Dump Analysis (Optional - Using Volatility3)

If you have Volatility3 available, you can analyze the memory dump: Findings: Windows 10 Build 26100 BackupHelper.exe (PID 2132) - Suspicious encryption-related process PowerShell (PID 5920) - Likely ran the BackupHelper program

```bash
# Identify the OS profile
vol -f memdump.dmp windows.info

# List running processes
vol -f memdump.dmp windows.pslist
```

### analysis: Step 1: Search Memory Strings for Encryption Clues

The provided memory_strings.txt file contains all strings extracted from the memory dump. Search for encryption-related keywords: Key Discoveries: 1. References to BackupHelper.exe and BackupHelper.cs 2. Mentions of DECRYPT_PRIVATE_KEY.zip 3. Log messages: "BackupHelper started: 2025-09-28T04:41:52.5463814Z" 4. Evidence of AES-CTR encryption: ;varoutput=aes.ctr.decrypt

```bash
# Look for encryption-related strings
grep -i "encrypt\|decrypt\|key\|aes\|rsa" memory_strings.txt | head -50

# Search for file references
grep -i "flag\|backup\|helper" memory_strings.txt | head -30
```

**Expected:** output=aes.

### exfiltration: Step 2: Extract ZIP Archive from Memory

The memory strings revealed a ZIP file containing decryption keys. Search for the ZIP file signature in the memory dump: Create a Python script to extract the ZIP file: Results: ZIP file found at offset 0x00004000 Extracted 1938 bytes to DECRYPT_PRIVATE_KEY.zip ZIP is password-protected

```bash
# Dump the BackupHelper process memory (if using Volatility)
vol -f memdump.dmp windows.memmap --pid 2132 --dump

# Search for ZIP signature in the dumped memory
grep -abo "PK" pid.2132.dmp | head -20
```

**Expected:** revealed a ZIP file containing decryption keys.

### exfiltration: Step 2: Extract ZIP Archive from Memory (command 2)

The memory strings revealed a ZIP file containing decryption keys. Search for the ZIP file signature in the memory dump: Create a Python script to extract the ZIP file: Results: ZIP file found at offset 0x00004000 Extracted 1938 bytes to DECRYPT_PRIVATE_KEY.zip ZIP is password-protected

```python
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

**Expected:** revealed a ZIP file containing decryption keys.

### analysis: Step 3: Find ZIP Password

Search the memory strings for the ZIP password: <REDACTED_SECRET> Found: ePDaACdOCwaMiYDG ZIP Contents: private.pem - RSA private key (1708 bytes) key.enc - RSA-encrypted symmetric key material (256 bytes)

```bash
# The ZIP password is likely stored in memory near the ZIP file reference
grep -B 5 -A 5 "DECRYPT_PRIVATE_KEY" memory_strings.txt

# Search for password patterns (alphanumeric strings)
grep -E '^[a-zA-Z0-9]{16}$' memory_strings.txt | head -20
```

### analysis: Step 3: Find ZIP Password (command 2)

Search the memory strings for the ZIP password: <REDACTED_SECRET> Found: ePDaACdOCwaMiYDG ZIP Contents: private.pem - RSA private key (1708 bytes) key.enc - RSA-encrypted symmetric key material (256 bytes)

```bash
# Extract ZIP contents
unzip -P ePDaACdOCwaMiYDG DECRYPT_PRIVATE_KEY.zip
```

### exploitation: Step 1: Decrypt the RSA-Encrypted Key

The key.enc file contains symmetric key material encrypted with RSA. Try decrypting it: Critical Insight: The 44-byte result (32+12) is a red flag. Standard AES modes use: CBC: 16-byte IV GCM: 12-byte nonce + 16-byte tag CTR: 8 or 16-byte nonce The correct approach uses RSA-OAEP padding: Results: 48 bytes decrypted successfully Format: 32-byte AES-256 key + 16-byte IV Key: 289ea58a38549d5faf7a97a6dd19cdf2ddc0496a8a64f99a77c643529c94b804 IV: <REDACTED_HASH>

```bash
# First attempt: PKCS1 padding (WRONG - but commonly tried first)
openssl pkeyutl -decrypt -inkey private.pem -in key.enc \
    -out key_pkcs1.bin -pkeyopt rsa_padding_mode:pkcs1

hexdump -C key_pkcs1.bin
# Result: 44 bytes (32-byte key + 12-byte nonce)
# This is INCORRECT - 12 bytes is unusual for standard AES modes
```

### exploitation: Step 1: Decrypt the RSA-Encrypted Key (command 2)

The key.enc file contains symmetric key material encrypted with RSA. Try decrypting it: Critical Insight: The 44-byte result (32+12) is a red flag. Standard AES modes use: CBC: 16-byte IV GCM: 12-byte nonce + 16-byte tag CTR: 8 or 16-byte nonce The correct approach uses RSA-OAEP padding: Results: 48 bytes decrypted successfully Format: 32-byte AES-256 key + 16-byte IV Key: 289ea58a38549d5faf7a97a6dd19cdf2ddc0496a8a64f99a77c643529c94b804 IV: <REDACTED_HASH>

```bash
# Correct decryption: OAEP padding
openssl pkeyutl -decrypt -inkey private.pem -in key.enc \
    -out key_oaep.bin -pkeyopt rsa_padding_mode:oaep

hexdump -C key_oaep.bin
```

### flag_recovery: Step 2: Decrypt the Flag File

Now that we have the correct key material (32-byte key + 16-byte IV), decrypt the flag: Alternative: Using OpenSSL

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
if pad_len  0:
    unpadded = decrypted[:-pad_len]
    result = unpadded.decode('utf-8')
    print("\n" + "="*70)
    print("SUCCESS!")
    print("="*70)
    print(result)
```

### flag_recovery: Step 2: Decrypt the Flag File (command 2)

Now that we have the correct key material (32-byte key + 16-byte IV), decrypt the flag: Alternative: Using OpenSSL

```bash
# Extract key and IV to separate files
dd if=key_oaep.bin of=aes_key.bin bs=1 count=32
dd if=key_oaep.bin of=aes_iv.bin bs=1 skip=32 count=16

# Decrypt using OpenSSL
openssl enc -d -aes-256-cbc -in flag.enc -out flag.txt \
    -K $(xxd -p -c 32 aes_key.bin) \
    -iv $(xxd -p -c 16 aes_iv.bin)

cat flag.txt
```

### flag_recovery: Capturing the Flag

Running the decryption script successfully reveals: [!success] Flag <REDACTED_FLAG>

Documented artifact:
=== CONFIDENTIAL RECOVERY ===
Note: This file contains the recovered data for decryption.
-----------------------------
FLAG:
<REDACTED_FLAG>
-----------------------------

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/Huntress '25/Day 13/🔍 I Forgot.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/Huntress%20'25/Day%2013/🔍%20I%20Forgot.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
