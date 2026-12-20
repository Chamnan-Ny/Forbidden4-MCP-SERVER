---
id: gap-forensics-dns-label-exfil
name: Indexed DNS label exfiltration
description: Reassemble indexed base32/base64/hex DNS labels, verify the footer CRC, and recover the exfiltrated blob.
category: forensics
triggers: [dns exfil, dns tunnel, base32 labels, indexed labels, pcap]
tools: [tshark, python3, base32]
artifacts: [.pcap, .pcapng, .cap]
requires: [attachment]
auto: true
trusted: true
priority: 90
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-brim-f1d37e]
references: [skill:forensics-category-overview, skill:challenge-brim-f1d37e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Indexed DNS label exfiltration

Use this when a pcap has many equal-length DNS labels under one suffix, often
with `NNN-` prefixes, an `h-` header, and an `e-<count>-<crc32>` footer.

## Steps

### 1. Cluster the labels and identify the suffix

```bash
tshark -r "{attachment}" -Y 'dns.flags.response==0' -T fields \
  -e frame.time_epoch -e ip.src -e dns.qry.name 2>/dev/null \
  | awk -F'\t' 'NF>=3 {n=$3; c[n]++} END {for (k in c) print c[k], k}' | sort -nr | head -40
```

The suffix is the longest common tail (for example `196b659c.k7.example.net`).
The payload is the first label, usually `NNN-<base32>`.

### 2. Reassemble by index and try containers

```python
import base64, re, zlib
labels = []  # replace with [(timestamp, name), ...] from tshark
suffix = "196b659c.k7.example.net"
chunks, header, footer = {}, None, None
for _, name in labels:
    payload = name[:-len(suffix)-1]
    if payload.startswith("h-"):
        header = base64.b32decode(payload[2:].upper() + "="*((-len(payload[2:]))%8))
    elif payload.startswith("e-"):
        m = re.match(r"e-([0-9a-f]+)-([0-9a-f]{8})$", payload)
        if m:
            footer = (int(m.group(1), 16), int(m.group(2), 16))
    else:
        m = re.match(r"([0-9a-f]{2,6})-(.+)$", payload)
        if m:
            chunks.setdefault(int(m.group(1), 16), m.group(2))
data = b"".join(
    base64.b32decode(chunks[i].upper() + "="*((-len(chunks[i]))%8))
    for i in sorted(chunks)
)
print(len(data), data[:8].hex(), header, footer)
if footer and footer[1] == zlib.crc32(data) & 0xffffffff:
    print("CRC OK; chunk count", footer[0])
open("exfil.bin", "wb").write(data)
```

### 3. Identify and unpack the blob

```bash
file exfil.bin
python3 - <<'PY'
import zlib
data = open('exfil.bin','rb').read()
for name, fn in [('zlib', zlib.decompress), ('gzip', __import__('gzip').decompress)]:
    try:
        out = fn(data)
        open('exfil.'+name, 'wb').write(out)
        print(name, len(out), out[:8].hex())
    except Exception:
        pass
PY
```

If it is a ZIP, list and extract it; if it is high-entropy, the key is usually
derived elsewhere (image stego, hostname, timestamp PRNG). Continue with
`png-palette-key`, `prng-seed-recovery`, and `kdf_search`.

## Expected

A valid container (ZIP/zlib/gzip) or a binary that the next KDF skill decrypts.

## Failure modes

- Alphabet is base32hex/base64url/base36: decode with that alphabet instead.
- Labels without indices: order by capture timestamp.
- Footer CRC fails: retransmits or out-of-order chunks; dedupe by index first.
