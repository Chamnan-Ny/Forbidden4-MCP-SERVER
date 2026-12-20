---
name: png-metadata-chunks
description: Extract PNG text chunks, EXIF metadata, and appended data that may contain a flag.
category: stego
triggers: [png, image, metadata, exif, chunk, text chunk, stego]
tools: [file, exiftool, strings, python3]
artifacts: [.png]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-fetching-secrets-stego-4c3a24]
references: [skill:stego-category-overview, skill:challenge-fetching-secrets-stego-4c3a24]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# PNG metadata and chunk extraction

Use when the challenge provides a PNG or mentions image metadata, text chunks,
LSB, or appended data.

## Steps

### 1. Inspect metadata and raw strings

```bash
file "{attachment}"
exiftool "{attachment}" 2>/dev/null || true
strings -a -n 4 "{attachment}" 2>/dev/null | grep -aE 'flag|ctf|secret|token|password|\{' | head -100 || true
```

### 2. Parse every PNG chunk

```python
import struct
import zlib
from pathlib import Path

path = Path(r"{attachment}")
data = path.read_bytes()
if not data.startswith(b"\x89PNG\r\n\x1a\n"):
    print("not a PNG")
    raise SystemExit(0)

offset = 8
while offset + 8 <= len(data):
    length = struct.unpack(">I", data[offset:offset + 4])[0]
    ctype = data[offset + 4:offset + 8]
    chunk = data[offset + 8:offset + 8 + length]
    print("chunk", ctype.decode("latin1"), "length", length)
    if ctype == b"tEXt":
        key, _, text = chunk.partition(b"\x00")
        print("tEXt", key.decode("latin1", "replace"), text.decode("latin1", "replace"))
    elif ctype == b"zTXt":
        key, _, rest = chunk.partition(b"\x00")
        try:
            text = zlib.decompress(rest[1:])
            print("zTXt", key.decode("latin1", "replace"), text.decode("latin1", "replace"))
        except Exception as exc:
            print("zTXt error", exc)
    elif ctype == b"iTXt":
        key, _, rest = chunk.partition(b"\x00")
        if len(rest) >= 2:
            compressed = rest[0] == 1
            rest = rest[2:]
            language, _, rest = rest.partition(b"\x00")
            translated, _, text = rest.partition(b"\x00")
            try:
                if compressed:
                    text = zlib.decompress(text)
                print(
                    "iTXt",
                    key.decode("latin1", "replace"),
                    language.decode("latin1", "replace"),
                    translated.decode("utf-8", "replace"),
                    text.decode("utf-8", "replace"),
                )
            except Exception as exc:
                print("iTXt error", exc)
    offset += 12 + length
    if ctype == b"IEND":
        break

if offset < len(data):
    print("appended bytes", len(data) - offset)
    print(data[offset:offset + 8192].decode("latin1", "replace"))
```

### 3. Scan the raw file for appended archives or text

```bash
grep -aE 'flag|ctf|secret|token|\{' "{attachment}" 2>/dev/null | head -40 || true
binwalk "{attachment}" 2>/dev/null | head -40 || true
```

## Expected

A tEXt/zTXt/iTXt value, EXIF comment, appended payload, or raw flag string.

## Failure modes

- No text chunks: inspect LSB planes and palette order.
- Encrypted or compressed chunks: decompress zTXt/iTXt payloads before scanning.
- Appended ZIP: carve it with `binwalk -e` or `foremost`.
