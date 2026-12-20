---
id: gap-forensics-python-pyc-staged-loader
name: Python pyc staged loader
description: Unpack a Python pyc loader that decrypts an embedded marshal stage with hashed XOR and zlib, then disassemble it safely.
category: forensics
triggers: [pyc, python bytecode, marshal, zlib, staged loader, malware]
tools: [python3, docker]
artifacts: [.pyc, .zip]
requires: [attachment]
auto: true
trusted: true
priority: 91
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-volatility-4c775f]
references: [skill:forensics-category-overview, skill:challenge-volatility-4c775f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
optional_tools: [dis]
---
# Python pyc staged loader

Use this for a downloaded `.pyc` that imports `marshal`/`zlib`/`hashlib` and
contains a large bytes constant instead of a readable script.

## Steps

### 1. Identify the Python version

```python
from pathlib import Path
data = Path("{attachment}").read_bytes()
print(data[:4].hex())
# 3.12 cb0d0d0a | 3.13 f30d0d0a | 3.11 a70d0d0a | 3.10 6f0d0d0a
# 3.9 610d0d0a | 3.8 550d0d0a | 3.7 420d0d0a
```

The header is 16 bytes for Python 3.7+. Load the remainder with `marshal`, but
do it in a disposable process: malformed data can crash `marshal.loads`.

### 2. Dump constants and find the loader blob

```python
import marshal, hashlib
raw = open("{attachment}","rb").read()
code = marshal.loads(raw[16:])
def walk(c, depth=0):
    print("  "*depth, c.co_name, [type(x).__name__ for x in c.co_consts])
    for x in c.co_consts:
        if isinstance(x, bytes) and len(x) >= 64:
            print("  "*depth, "BLOB", len(x), hashlib.sha256(x).hexdigest()[:16])
        if hasattr(x, "co_code"):
            walk(x, depth+1)
walk(code)
```

### 3. Reproduce the common hashed-XOR + zlib stage

```python
import hashlib, marshal, zlib
blob = b""  # the large bytes constant
material = b""  # e.g. run.bat + README.txt contents, in the code's order
key = hashlib.sha256(material).digest()
stream = b""; i = 0
while len(stream) < len(blob):
    stream += hashlib.sha256(key + i.to_bytes(4, "big")).digest(); i += 1
stage = zlib.decompress(bytes(a ^ b for a, b in zip(blob, stream)))
print(marshal.loads(stage))
```

### 4. Disassemble with the matching interpreter

```bash
docker run --rm -v "$PWD:/w" -w /w ctf-hunter-solver python3 - <<'PY'
import marshal, dis
dis.dis(marshal.loads(open('stage.marshal','rb').read()), depth=2)
PY
```

The MCP tool `unpack_python_loader` automates all of this, including sibling-file
key permutations, and runs the parse in a disposable worker.

## Expected

A second-stage marshalled code object whose names/constants reveal the exfil
protocol, key derivation, and any image/time dependency.

## Failure modes

- zlib fails: the key may include the hostname, an image-derived value, or a
  timestamp-derived salt/nonce; move to the PRNG/stego/KDF skills.
- `marshal.loads` crashes: use the MCP tool or a subprocess, never the main shell.
- Decompiler fails on 3.12: use `dis` in a matching Python container, not a
  different minor version.
