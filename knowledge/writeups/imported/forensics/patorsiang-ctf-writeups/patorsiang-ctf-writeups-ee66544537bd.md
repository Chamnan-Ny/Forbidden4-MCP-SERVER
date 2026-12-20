# Skibidi Format

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3BFC589C3C637992`
> Repository: patorsiang/ctf-writeups
> Original path: events/2024/tcp1p/forensics/skibidi-format/README.md
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2024/tcp1p/forensics/skibidi-format/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** TCP1P 2024
**Difficulty:** 

## Description

Event: TCP1P 2024 Category: Forensics Difficulty: Unknown Status: Solved Main Writeup: main.ipynb Files: main.ipynb, dist/spec.html, dist/suisei.skibidi, output_image.png Skills Learned: Reading a custom file format, AES-GCM decryption, Zstandard decompression, image reconstruction Open the File: <REDACTED_FLAG>

## Concept

Event: TCP1P 2024 Category: Forensics Difficulty: Unknown Status: Solved Main Writeup: main.ipynb Files: main.ipynb, dist/spec.html, dist/suisei.skibidi, output_image.png Skills Learned: Reading a custom file format, AES-GCM decryption, Zstandard decompression, image reconstruction Open the File: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Skibidi Format and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Metadata
- Metadata (command 2)
- Metadata (command 3)

## Tools

python, file, pycryptodome

## Phases

### analysis: Metadata

Event: TCP1P 2024 Category: Forensics Difficulty: Unknown Status: Solved Main Writeup: main.ipynb Files: main.ipynb, dist/spec.html, dist/suisei.skibidi, output_image.png Skills Learned: Reading a custom file format, AES-GCM decryption, Zstandard decompression, image reconstruction Open the File: <REDACTED_FLAG>

```python
with open('./dist/suisei.skibidi', 'rb') as file:
    data = file.read()
```

**Expected:** output_image.

### analysis: Metadata (command 2)

Event: TCP1P 2024 Category: Forensics Difficulty: Unknown Status: Solved Main Writeup: main.ipynb Files: main.ipynb, dist/spec.html, dist/suisei.skibidi, output_image.png Skills Learned: Reading a custom file format, AES-GCM decryption, Zstandard decompression, image reconstruction Open the File: <REDACTED_FLAG>

```python
# Reading the first 58 bytes (header)
header = data[:58]
magic_number = header[:4].decode()  # SKB1
width = int.from_bytes(header[4:8], 'little')  # Image width
height = int.from_bytes(header[8:12], 'little')  # Image height
color_channels = header[12]  # Number of color channels
compression_method = header[13]  # Compression method (1 for Zstandard)
aes_key = header[14:46]  # AES-256 Key (32 bytes)
aes_iv = header[46:58]  # AES IV (12 bytes)
```

**Expected:** output_image.

### analysis: Metadata (command 3)

Event: TCP1P 2024 Category: Forensics Difficulty: Unknown Status: Solved Main Writeup: main.ipynb Files: main.ipynb, dist/spec.html, dist/suisei.skibidi, output_image.png Skills Learned: Reading a custom file format, AES-GCM decryption, Zstandard decompression, image reconstruction Open the File: <REDACTED_FLAG>

```python
from Crypto.Cipher import AES

# Create AES-GCM cipher object
cipher = AES.new(aes_key, AES.MODE_GCM, nonce=aes_iv)

# Decrypt the encrypted data (everything after the header)
encrypted_data = data[58:]
decrypted_data = cipher.decrypt(encrypted_data)
```

**Expected:** output_image.

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `events/2024/tcp1p/forensics/skibidi-format/README.md`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2024/tcp1p/forensics/skibidi-format/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
