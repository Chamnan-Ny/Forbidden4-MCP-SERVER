# CTF Forensics - Disk and Memory Analysis - BSON (Binary JSON) Format Reconstruction (IceCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6039023EC5791FD1`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#bson-binary-json-format-reconstruction-icectf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

BSON is MongoDB's binary serialization format. Corrupted BSON files need header repair before parsing, and may contain base64-encoded file fragments.

## Concept

Apply the documented BSON (Binary JSON) Format Reconstruction (IceCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented BSON (Binary JSON) Format Reconstruction (IceCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- BSON is MongoDB's binary serialization format. Corrupted BSON files need header repair before parsing, and may contain base64-encoded file fragments.
- BSON (Binary JSON) Format Reconstruction (IceCTF 2016)

## Tools

python, file

## Phases

### analysis: Recognize BSON (Binary JSON) Format Reconstruction (IceCTF 2016)

BSON is MongoDB's binary serialization format. Corrupted BSON files need header repair before parsing, and may contain base64-encoded file fragments.

### exploitation: BSON (Binary JSON) Format Reconstruction (IceCTF 2016)

Apply the documented bson (binary json) format reconstruction (icectf 2016) technique with challenge-specific parameters and inspect the result.

```python
import bson

# BSON header: first 4 bytes = little-endian document size
# Fix corrupted header by setting correct size
with open('data.bson', 'rb') as f:
    data = bytearray(f.read())

# Fix size header if corrupted (e.g., missing first 3 bytes)
import struct
correct_size = len(data) + 3  # account for missing bytes
data = struct.pack('<I', correct_size)[1:] + data  # prepend missing bytes

# Parse BSON documents
docs = bson.decode_all(bytes(data))
for doc in docs:
    print(doc)

# Reconstruct file from BSON chunks (common pattern):
# Each document has: {index: N, data: "base64_chunk"}
import base64
chunks = sorted(docs, key=lambda d: d.get('index', d.get('i', 0)))
reconstructed = b''
for chunk in chunks:
    b64_data = chunk.get('data', chunk.get('d', ''))
    reconstructed += base64.b64decode(b64_data)

with open('reconstructed.png', 'wb') as f:
    f.write(reconstructed)
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#bson-binary-json-format-reconstruction-icectf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
