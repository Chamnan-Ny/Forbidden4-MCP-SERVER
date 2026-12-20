# skibidi-format

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6C23A347927731FA`
> Repository: patorsiang/ctf-writeups
> Original path: events/2024/tcp1p/forensics/skibidi-format/main.ipynb
> Source: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2024/tcp1p/forensics/skibidi-format/main.ipynb
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Open the File: <REDACTED_FLAG>

## Concept

Reproduce the documented solution for skibidi-format and recover the flag.

## Objective

Reproduce the documented solution for skibidi-format and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
with open('./dist/suisei.skibidi', 'rb') as file:
    data = file.read()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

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

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
from Crypto.Cipher import AES

# Create AES-GCM cipher object
cipher = AES.new(aes_key, AES.MODE_GCM, nonce=aes_iv)

# Decrypt the encrypted data (everything after the header)
encrypted_data = data[58:]
decrypted_data = cipher.decrypt(encrypted_data)
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
import zstandard as zstd

channels = 4
decompressed_size = width * height * channels  # Example for image size
decompressor = zstd.ZstdDecompressor()
pixel_data = decompressor.decompress(decrypted_data, decompressed_size)
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
from PIL import Image
import numpy as np

# Reshape pixel data based on width, height, and channels
pixel_array = np.frombuffer(pixel_data, dtype=np.uint8)
pixel_array = pixel_array.reshape((height, width, color_channels))

# Create an image object
img = Image.fromarray(pixel_array)

# Save or display the image
img.save('output_image.png')
img.show()
```

## Source

- Repository: `patorsiang/ctf-writeups`
- Path: `events/2024/tcp1p/forensics/skibidi-format/main.ipynb`
- Commit: `035b7b41773f74bca12eb1cda7b3facfa567966b`
- URL: https://github.com/patorsiang/ctf-writeups/blob/035b7b41773f74bca12eb1cda7b3facfa567966b/events/2024/tcp1p/forensics/skibidi-format/main.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
