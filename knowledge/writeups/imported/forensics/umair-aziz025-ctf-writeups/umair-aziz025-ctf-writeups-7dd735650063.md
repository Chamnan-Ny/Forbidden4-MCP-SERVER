# Ninja-Nerds (Forensics, 100) - Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-55E758E06860E9A0`
> Repository: umair-aziz025/CTF_WRITEUPS
> Original path: UMass CTF 2026/writeups/Ninja-Nerds.md
> Source: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/UMass%20CTF%202026/writeups/Ninja-Nerds.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** UMass CTF 2026
**Difficulty:** 

## Description

Name: Ninja-Nerds Category: Forensics Difficulty: Medium Author: mrgreenhathacker Prompt: where are your little ninja-nerds? File: C:\Users\stxrdust\Downloads\challenge.png

## Concept

Name: Ninja-Nerds Category: Forensics Difficulty: Medium Author: mrgreenhathacker Prompt: where are your little ninja-nerds? File: C:\Users\stxrdust\Downloads\challenge.png

## Objective

Recover the hidden flag from the PNG and output it in UMASS{...} format.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1) Basic triage
- 2) PNG chunk check
- 4) Robust extraction by brute-force decode search
- Final flag

## Tools

python, strings, file

## Phases

### analysis: 1) Basic triage

Check file metadata and obvious embedded strings. Result: PNG RGB, 640x360 No metadata hints No direct raw-byte flag hit

```bash
$img='C:\Users\stxrdust\Downloads\challenge.png'
Test-Path $img
Get-Item $img | Select-Object FullName,Length,LastWriteTime
python -c "from PIL import Image; img=Image.open(r'C:\Users\stxrdust\Downloads\challenge.png'); print(img.format, img.mode, img.size, img.info)"
python -c "import re; d=open(r'C:\Users\stxrdust\Downloads\challenge.png','rb').read(); print(re.findall(b'UMASS\\{[^}]{1,200}\\}', d))"
```

### analysis: 2) PNG chunk check

Verify there are no custom chunks with embedded payloads. Result: Only standard chunks: IHDR, IDAT, IEND No custom chunk payload path

```python
import struct
from collections import Counter

p = r"C:\Users\stxrdust\Downloads\challenge.png"
with open(p, "rb") as f:
    d = f.read()

assert d[:8] == b"\x89PNG\r\n\x1a\n"
o = 8
types = []
while o < len(d):
    ln = int.from_bytes(d[o:o+4], "big")
    typ = d[o+4:o+8]
    types.append(typ.decode("latin1"))
    o += 12 + ln
    if typ == b"IEND":
        break

print(Counter(types))
```

### exploitation: 4) Robust extraction by brute-force decode search

This script solved the challenge. Output (key line): ("B", 1, 0, True, b"<REDACTED_FLAG>")

```python
import re
import numpy as np
from PIL import Image

img = np.array(Image.open(r"C:\Users\stxrdust\Downloads\challenge.png").convert("RGB"), dtype=np.uint8)
patterns = [
    re.compile(rb"UMASS\{[^}]{1,200}\}"),
    re.compile(rb"flag\{[^}]{1,200}\}", re.I),
]

def bits_to_bytes(bits, msb=True):
    n = (len(bits) // 8) * 8
    bits = bits[:n].reshape(-1, 8)
    w = np.array([128, 64, 32, 16, 8, 4, 2, 1] if msb else [1, 2, 4, 8, 16, 32, 64, 128], dtype=np.uint8)
    return (bits * w).sum(axis=1).astype(np.uint8).tobytes()

orders = [
    ("RGB", [0, 1, 2]),
    ("RBG", [0, 2, 1]),
    ("GRB", [1, 0, 2]),
    ("GBR", [1, 2, 0]),
    ("BRG", [2, 0, 1]),
    ("BGR", [2, 1, 0]),
    ("R", [0]),
    ("G", [1]),
    ("B", [2]),
]

hits = []
for oname, ordc in orders:
    data = img[:, :, ordc].reshape(-1)
    for bits_used in [1, 2, 3, 4]:
        # Collect bit streams from bit0..bit(bits_used-1)
        bseq = [((data >> b) & 1).astype(np.uint8) for b in range(bits_used)]
        bits = np.concatenate(bseq)

        for shift in range(8):
            sbits = bits[shift:]
            for msb in [True, False]:
                by = bits_to_bytes(sbits, msb)
                for p in patterns:
                    m = p.search(by)
                    if m:
                        hits.append((oname, bits_used, shift, msb, m.group(0)))

print("hits:", len(hits))
for h in hits:
    print(h)
```

### flag_recovery: Final flag

Perform the documented Final flag step.

**Expected:** <REDACTED_FLAG>

### analysis: Repro one-liner (minimal)

Perform the documented Repro one-liner (minimal) step.

```python
import re, numpy as np
from PIL import Image
img=np.array(Image.open(r"C:\Users\stxrdust\Downloads\challenge.png").convert("RGB"),dtype=np.uint8)
bits=(img[:,:,2].reshape(-1)&1).astype(np.uint8)
by=(bits[:(len(bits)//8)*8].reshape(-1,8)*np.array([128,64,32,16,8,4,2,1],dtype=np.uint8)).sum(axis=1).astype(np.uint8).tobytes()
print(re.search(rb"UMASS\{[^}]{1,200}\}",by).group(0).decode())
```

## Source

- Repository: `umair-aziz025/CTF_WRITEUPS`
- Path: `UMass CTF 2026/writeups/Ninja-Nerds.md`
- Commit: `6146a7dc24011d0b95b3d937eafbe2cd343c24d8`
- URL: https://github.com/umair-aziz025/CTF_WRITEUPS/blob/6146a7dc24011d0b95b3d937eafbe2cd343c24d8/UMass%20CTF%202026/writeups/Ninja-Nerds.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
