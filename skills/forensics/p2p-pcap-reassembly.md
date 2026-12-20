---
id: gap-forensics-p2p-reassembly
name: Custom P2P/multiplex PCAP reassembly
description: Extract an indexed custom TCP protocol, sort segments, decompress, and reconstruct the flag.
category: forensics
triggers: [p2p, multiplex, custom protocol, pcap reassembly, indexed segments]
tools: [tshark, python3]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 76
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-creepy-crawling-forensics-626189]
references: [skill:forensics-category-overview, skill:challenge-creepy-crawling-forensics-626189]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
optional_tools: [zlib, hashlib]
---
# Custom P2P/multiplex PCAP reassembly

## Steps

### 1. Extract the raw TCP stream

```bash
tshark -r "{attachment}" -q -z follow,tcp,raw,0 > "{workspace}/stream.txt" 2>/dev/null || true
head -20 "{workspace}/stream.txt"
```

If the protocol uses a different stream index, repeat with 1, 2, ... until the framed records appear.

### 2. Sort segments and decompress

```python
import re, zlib, pathlib
raw = pathlib.Path("{workspace}/stream.txt").read_text(errors="ignore")
parts = re.findall(r'flag\[(\d+)\]\s*=\s*([0-9a-fA-F]+)', raw)
ordered = sorted(((int(i), bytes.fromhex(h)) for i, h in parts), key=lambda x: x[0])
out = b"".join(zlib.decompress(b) for _, b in ordered)
pathlib.Path("{workspace}/reassembled.bin").write_bytes(out)
print("segments", len(ordered), "bytes", len(out), out[:80])
```

Adapt the regex to the actual header if it is not `flag[n]=`.

### 3. Map chunks to characters

```python
import hashlib, pathlib
data = pathlib.Path("{workspace}/reassembled.bin").read_bytes()
chunks = [data[i:i+16] for i in range(0, len(data), 16)]  # adapt chunk size
mapping = {hashlib.md5(bytes([c])).hexdigest(): chr(c) for c in range(32, 127)}
print("".join(mapping.get(hashlib.md5(c).hexdigest(), "?") for c in chunks))
```

## Expected

`reassembled.bin` and the reconstructed flag string.
