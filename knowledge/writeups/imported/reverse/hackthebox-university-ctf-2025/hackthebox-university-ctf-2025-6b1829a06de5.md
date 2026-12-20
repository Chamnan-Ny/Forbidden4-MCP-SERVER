# htb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-5AEEB708AC0684DC`
> Repository: hackthebox/university-ctf-2025
> Original path: reversing/CloudyCore/htb/solve.py
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/CloudyCore/htb/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

decrypt_bytes.py
A standalone script to perform the final XOR decryption.

It takes the hardcoded 40-byte obfuscated payload and the
hardcoded 4-byte key, XORs them, and decompresses the result.

## Concept

decrypt_bytes.py
A standalone script to perform the final XOR decryption.

It takes the hardcoded 40-byte obfuscated payload and the
hardcoded 4-byte key, XORs them, and decompresses the result.

## Objective

Use the documented htb script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- htb
- reverse_engineering
- Python

## Tools

python

## Phases

### analysis: Review the documented script

decrypt_bytes.py
A standalone script to perform the final XOR decryption.

It takes the hardcoded 40-byte obfuscated payload and the
hardcoded 4-byte key, XORs them, and decompresses the result.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: htb

Run the documented htb script with challenge-specific values.

```python
#!/usr/bin/env python3

"""
decrypt_bytes.py
A standalone script to perform the final XOR decryption.

It takes the hardcoded 40-byte obfuscated payload and the
hardcoded 4-byte key, XORs them, and decompresses the result.
"""

import struct
import zlib

# --- Configuration ---
# The 40 bytes you extracted from extract_payload_bytes.py
HEX_PAYLOAD_OBF = (
    "13 af 8a 29 1a 99 0f ef 5a 1b 34 88 e7 44 4f 09"
    "59 bd 76 13 45 00 57 0b 5d 7d d0 24 6b 5e 5b 29"
    "e3 00 00 00"
)

# The "breadcrumb" key
VERIFIED_KEY = b'k3y!'

# --- "Known Pattern" Helper Functions ---

def xor_repeating(data, key_bytes):
    """(Known Pattern #2) Applies a repeating-key XOR."""
    out = bytearray()
    klen = len(key_bytes)
    for i, b in enumerate(data):
        out.append(b ^ key_bytes[i % klen])
    return bytes(out)

def hex_dump(data, length=16, prefix="  "):
    """Prints a nice hex dump, similar to xxd."""
    for i in range(0, len(data), length):
        chunk = data[i:i + length]
        hex_offset = f"{i:08x}:"
        hex_values = " ".join(f"{b:02x}" for b in chunk).ljust(length * 3 - 1)
        ascii_values = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        print(f"{prefix}{hex_offset} {hex_values}  |{ascii_values}|")

# --- Main execution ---

def decrypt_payload():
    print("--- Decrypting Hardcoded Payload ---")
    
    # 1. Convert hex string to raw bytes
    payload_obf = bytes.fromhex(HEX_PAYLOAD_OBF)
    print(f"Loaded {len(payload_obf)} bytes of obfuscated data:")
    hex_dump(payload_obf)

    # 2. Decrypt with XOR (Step 2 from our flow)
    print(f"\nDecrypting with repeating-key XOR (Key: {VERIFIED_KEY}) ...")
    payload_compressed = xor_repeating(payload_obf, VERIFIED_KEY)
    
    # 3. Verify Zlib Header (Step 3 from our flow)
    print("\nVerifying result (should be zlib-compressed data):")
    hex_dump(payload_compressed)
    
    if not payload_compressed.startswith(b'\x78'):
        print("\n[FAIL] Zlib header not found! Key or data is wrong.")
        return

    # 4. Get the Flag (Step 4 from our flow)
    print("\n[SUCCESS] Zlib header found! Decompressing...")
    try:
        flag_bytes = zlib.decompress(payload_compressed)
        flag = flag_bytes.rstrip(b'\x00').decode('utf-8')
        
        print("\n" + "="*30)
        print(f"  FLAG: {flag}")
        print("="*30)
        
    except zlib.error as e:
        print(f"  [FAIL] Zlib decompression FAILED: {e}")

if __name__ == "__main__":
    decrypt_payload()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `reversing/CloudyCore/htb/solve.py`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/CloudyCore/htb/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
