---
id: sparse-fake-disk-image-nonzero-extent-mapping-and-remnant-deobfuscation
name: Sparse fake disk image — nonzero extent mapping and remnant deobfuscation
description: A disk image carries an unrecognized custom magic (for example FAKEFATFS) and no valid partition table or filesystem, so mmls/fsstat/fls all fail. Almost the entire image is zero; only a few isolated nonzero extents exist. Map those extents, separate decoys (high-entropy random blocks, a lone 4-byte file signature) from surviving deleted-data remnants (printable strings), then deobfuscate the remnant with a single-byte XOR sweep and base decoding.
category: forensics
triggers: [disk image magic is not fat ntfs ext and tools report unknow, deleted-file challenge on a tiny image with very few nonzero, printable remnant surrounded by nul bytes, remnant looks like an encoding but no standard decoder accep, sparse, fake, disk, image, nonzero, extent]
tools: [python3, xxd, strings, blkid, mmls, fsstat, fls]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: sparse-fake-disk-image-extent-remnant-deobfuscation
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Sparse fake disk image — nonzero extent mapping and remnant deobfuscation

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `sparse-fake-disk-image-extent-remnant-deobfuscation.json` (`TECH-F61544EA7D53E305`)
**Source validation:** `tested`

## When to use

- disk image magic is not FAT/NTFS/ext and tools report unknown filesystem
- deleted-file challenge on a tiny image with very few nonzero regions
- printable remnant surrounded by NUL bytes
- remnant looks like an encoding but no standard decoder accepts it

## Steps

### 1. Confirm the image is custom and map nonzero extents

Try the normal layer-0 tools first. When they fail and the magic is custom, stop fighting the filesystem and scan raw bytes for every nonzero span, merging small gaps. This reduces a multi-megabyte image to a short list of candidate regions.

```python
d = open('disk.img','rb').read()
spans = []; start = None; last = None
for i, b in enumerate(d):
    if b != 0:
        if start is None: start = i
        last = i
    elif start is not None and i - last > 64:
        spans.append((start, last)); start = None; last = None
if start is not None: spans.append((start, last))
for a, b in spans:
    seg = d[a:b+1]
    printable = sum(32 <= x < 127 for x in seg) / len(seg)
    print(hex(a), hex(b), len(seg), 'printable=%.2f' % printable, seg[:16].hex())
```

**Expected:** A short list of spans: one header, several random-looking blocks, and one or more printable remnants.

### 2. Separate decoys from the deleted remnant

Dump each extent. Rank by printable ratio and entropy. High-entropy blocks and a lone file signature with zeros after it are decoys; a contiguous printable run in zeroed space is the surviving deleted-data remnant.

```python
import collections, math
for a, b in spans:
    seg = d[a:b+1]
    c = collections.Counter(seg)
    h = -sum(v/len(seg)*math.log2(v/len(seg)) for v in c.values())
    print(hex(a), 'entropy=%.2f' % h, repr(seg[:64]))
```

**Expected:** The remnant shows up as a printable ASCII/Base64-like string with entropy well below 8.

### 3. Sweep single-byte XOR and decode the remnant

Forensic remnants are often obfuscated, not encrypted. XOR the printable remnant with every one-byte key; at each key test whether the result is canonical Base64/hex or contains the flag prefix. Decode the winning candidate and require a round-trip match.

```python
import base64, binascii
rem = d[OFFSET:OFFSET+LEN]          # printable remnant
for k in range(256):
    x = bytes(c ^ k for c in rem)
    try:
        raw = base64.b64decode(x, validate=True)
    except Exception:
        continue
    if base64.b64encode(raw) == x and all(32 <= c < 127 for c in raw):
        print('key', k, 'base64', x.decode(), 'plain', raw.decode())
for k in range(256):
    x = bytes(c ^ k for c in rem)
    if b'PREFIX{' in x or b'flag' in x.lower():
        print('key', k, x)
```

**Expected:** One key yields canonical Base64 whose decoded bytes are a valid PREFIX{...} flag (and re-encoding reproduces the Base64 exactly).

### 4. Validate and preserve evidence

Check the flag format, confirm base64(XOR(remnant,key)) equals the Base64 string, and record the exact offset, key, and image hash. Do not overwrite the original image.

```python
assert raw.startswith(b'PREFIX{') and raw.endswith(b'}')
print('offset', hex(OFFSET), 'xor_key', k, 'sha256', __import__('hashlib').sha256(d).hexdigest())
```

**Expected:** Deterministic, reproducible flag with artifact-level provenance.

## Placeholders to review

`OFFSET`, `LEN`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
