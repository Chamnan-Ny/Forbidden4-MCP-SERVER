# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A34A5248DEA816DD`
> Repository: hackthebox/university-ctf-2025
> Original path: reversing/CloudyCore/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/CloudyCore/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

Cloudy-Core 16th 12 2025 Prepared By: kailash Challenge Author: kailash Difficulty: Medium Classification: Official

## Concept

Based on our enumeration (strings and Netron), we have identified two key data tensors: 1. A 4-element float32 "meta" tensor (possibly our key). 2. A 9-element float32 "payload" tensor (possibly our encrypted data). Reversing the Key Algorithm: We first need to figure out how the 4 float32 "meta" elements (16 bytes total) are used to create the decryption key. Our initial hypothesis is to check for a simple byte-to-float conversion (a value from 0-255).We can come up with a simple python program to do this and check the values. This script uses the tensorflow library to load the model, find the _first_ tensor with 4 elements and the _first_ with 9, and print their float values. when we run t

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Python scripting
- Basic cryptography primitives

## Tools

python, strings, file

## Phases

### analysis: Finding the vulnerability

Based on our enumeration (strings and Netron), we have identified two key data tensors: 1. A 4-element float32 "meta" tensor (possibly our key). 2. A 9-element float32 "payload" tensor (possibly our encrypted data). Reversing the Key Algorithm: We first need to figure out how the 4 float32 "meta" elements (16 bytes total) are used to create the decryption key. Our initial hypothesis is to check for a simple byte-to-float conversion (a value from 0-255).We can come up with a simple python program

```python
import tensorflow as tf
import numpy as np

interpreter = tf.lite.Interpreter(model_path="snownet_stronger.tflite")
interpreter.allocate_tensors()

all_tensors = interpreter.get_tensor_details()
meta_details = next(t for t in all_tensors if np.prod(t['shape']) == 4)
payload_details = next(t for t in all_tensors if np.prod(t['shape']) == 9)
meta_floats = interpreter.get_tensor(meta_details['index']).flatten()
payload_floats = interpreter.get_tensor(payload_details['index']).flatten()

print(f"Meta Floats: {meta_floats}")
print(f"Payload Floats: {payload_floats}")
```

**Expected:** output like 1.

### analysis: Finding the vulnerability (command 2)

Based on our enumeration (strings and Netron), we have identified two key data tensors: 1. A 4-element float32 "meta" tensor (possibly our key). 2. A 9-element float32 "payload" tensor (possibly our encrypted data). Reversing the Key Algorithm: We first need to figure out how the 4 float32 "meta" elements (16 bytes total) are used to create the decryption key. Our initial hypothesis is to check for a simple byte-to-float conversion (a value from 0-255).We can come up with a simple python program

Documented artifact:
[ 6.1588016e-14 -4.4441445e+28 -5.4198931e-34  2.4949116e-33
  3.1142921e-27  4.1407697e-32  9.0417994e-17  4.8709663e-14
  3.1809475e-43]

**Expected:** output like 1.

### exploitation: Exploitation

For our stage 1 . We will write a "test harness" script to check all potential 'meta' tensors and all common derivation algorithms to find a human-readable key . There are 2 ways that this can go from here . The first way is we find a human readable key , which looks readable and we can then confirm this is the correct approach also making it the challenge significantly easier. The second way being we find no human readable key and we have to hypothesize that the key is in a non-readable format

```python
import tensorflow as tf
import numpy as np
import struct
import warnings
import os

warnings.filterwarnings("ignore", message=".*TFLiteConverter.*", category=UserWarning)
tf.get_logger().setLevel('ERROR')

TFLITE_FILE = "snownet_stronger.tflite"
KEY_FLOAT_COUNT = 4

def get_key_from_LSB(floats):
    key = bytearray()

    for f in floats:
        u32 = struct.unpack("> 24) & 0xFF)  # MSB
    return bytes(key)
    
def get_key_from_Byte1(floats):
    key = bytearray()
    for f in floats:
        u32 = struct.unpack("> 8) & 0xFF)
    return bytes(key)

def get_key_from_Byte2(floats):
    key = bytearray()
    for f in floats:
        u32 = struct.unpack("> 16) & 0xFF)
    return bytes(key)

def is_printable(key_bytes):
    if not key_bytes or len(key_bytes) != KEY_FLOAT_COUNT:
        return False
    return all(32  Found potential meta tensor at index {details['index']} (shape {shape})")

    if not potential_meta_tensors:
        print("\nError: Could not find any tensors with {KEY_FLOAT_COUNT} elements.")
        return

 
    print("\n--- Testing Key Derivation Algorithms ---")
    found_key = False
    key_algorithms_to_try = [
        ("LSB", get_key_from_LSB),
        ("MSB", get_key_from_MSB),
        ("Byte1", get_key_from_Byte1),
        ("Byte2", get_key_from_Byte2)
    ]

    for meta_details in potential_meta_tensors:
        meta_tensor = interpreter.get_tensor(meta_details['index'])
        if np.all(meta_tensor == 0):
            print(f"\nSkipping meta tensor {meta_details['index']} (all zeros)")
            continue
      
        print(f"\nTesting meta tensor {meta_details['index']}...")
        for name, key_func in key_algorithms_to_try:
            derived_key = key_func(meta_tensor.flatten())
            if is_printable(derived_key):
                print(f"  [!!! SUCCESS !!!]")
                print(f"  Found HUMAN-READABLE key: '{derived_key.decode()}'")
                print(f"  Using algorithm: {name}")
                found_key = True
            else:
                print(f"  > Tried {name}, got non-printable key: {derived_key.hex()}")
    if not found_key:
        print("\n--- Search Complete ---")
        print("No human-readable keys were found.")
        print("The key is likely non-printable (like 'd50598bc')")
        print("and can only be verified by decrypting the payload.")

if __name__ == "__main__":
    find_keys()
```

**Expected:** Scanning for potential key tensors (size=4)...
  > Found potential meta tensor at index 1 (shape [1 4])
  > Found potential meta tensor at index 3 (shape [1 4])
--- Testing Key Derivation Algorithms ---
Skipping meta tensor 1 (all zeros)
Testing meta tensor 3...
  [!!! SUCCESS !!!]
  Found HUMAN-READABLE key: 'k3y!'
  Using algorithm: LSB
  > Tried MSB, got non-printable key: 00000000
  > Tried Byte1, got non-printable key: 00000000
  [!!! SUCCESS !!!]
  Found HUMAN-READABLE key: '@@@@'
  Using algorithm: Byte2

### exploitation: Exploitation (command 2)

For our stage 1 . We will write a "test harness" script to check all potential 'meta' tensors and all common derivation algorithms to find a human-readable key . There are 2 ways that this can go from here . The first way is we find a human readable key , which looks readable and we can then confirm this is the correct approach also making it the challenge significantly easier. The second way being we find no human readable key and we have to hypothesize that the key is in a non-readable format

```python
def floats_to_bytes_as_bitpatterns(floats):
    byte_array = bytearray()
    for f in floats:
        u32 = struct.unpack("<I", struct.pack("<f", f))[0]
        byte_array.extend(struct.pack("<I", u32))
    return bytes(byte_array)

def xor_repeating(data, key):
    out = bytearray()
    klen = len(key)
    for i, b in enumerate(data):
        out.append(b ^ key[i % klen])
    return bytes(out)
```

**Expected:** Scanning for potential key tensors (size=4)...
  > Found potential meta tensor at index 1 (shape [1 4])
  > Found potential meta tensor at index 3 (shape [1 4])
--- Testing Key Derivation Algorithms ---
Skipping meta tensor 1 (all zeros)
Testing meta tensor 3...
  [!!! SUCCESS !!!]
  Found HUMAN-READABLE key: 'k3y!'
  Using algorithm: LSB
  > Tried MSB, got non-printable key: 00000000
  > Tried Byte1, got non-printable key: 00000000
  [!!! SUCCESS !!!]
  Found HUMAN-READABLE key: '@@@@'
  Using algorithm: Byte2

### flag_recovery: Getting the flag

The Exploit can be represented by code as:

```python
#!/usr/bin/env python3

import struct
import zlib

HEX_PAYLOAD_OBF = (
    "13 af 8a 29 1a 99 0f ef 5a 1b 34 88 e7 44 4f 09"
    "59 bd 76 13 45 00 57 0b 5d 7d d0 24 6b 5e 5b 29"
    "e3 00 00 00"
)
VERIFIED_KEY = b'k3y!'

def xor_repeating(data, key_bytes):
    out = bytearray()
    klen = len(key_bytes)
    for i, b in enumerate(data):
        out.append(b ^ key_bytes[i % klen])
    return bytes(out)

def hex_dump(data, length=16, prefix="  "):
    for i in range(0, len(data), length):
        chunk = data[i:i + length]
        hex_offset = f"{i:08x}:"
        hex_values = " ".join(f"{b:02x}" for b in chunk).ljust(length * 3 - 1)
        ascii_values = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        print(f"{prefix}{hex_offset} {hex_values}  |{ascii_values}|")

def decrypt_payload():
    print("--- Decrypting Hardcoded Payload ---")
    payload_obf = bytes.fromhex(HEX_PAYLOAD_OBF)
    print(f"Loaded {len(payload_obf)} bytes of obfuscated data:")
    hex_dump(payload_obf)
    print(f"\nDecrypting with repeating-key XOR (Key: {VERIFIED_KEY}) ...")
    payload_compressed = xor_repeating(payload_obf, VERIFIED_KEY)
    print("\nVerifying result (should be zlib-compressed data):")
    hex_dump(payload_compressed)
    if not payload_compressed.startswith(b'\x78'):
        print("\n[FAIL] Zlib header not found! Key or data is wrong.")
        return
        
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

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `reversing/CloudyCore/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/reversing/CloudyCore/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
