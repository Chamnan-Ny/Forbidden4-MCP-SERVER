---
name: nested-archive-extract
description: Recursively extract nested archives and scan every extracted file for a flag.
category: misc
triggers: [archive, zip, tar, gzip, nested, extract, 7z, rar, bundle]
tools: [file, 7z, unzip, tar, strings, python3]
artifacts: [.zip, .tar, .gz, .tgz, .bz2, .xz, .7z, .rar]
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: tested
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-hot-off-the-press-malware-879-solves-50-points-5279fa]
references: [skill:misc-category-overview, skill:challenge-hot-off-the-press-malware-879-solves-50-points-5279fa]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Nested archive extraction

Use when the challenge provides an archive or a file that may contain another
archive. The goal is to unpack every layer and scan the leaves.

## Steps

### 1. Identify the container

```bash
file "{attachment}"
7z l "{attachment}" 2>/dev/null | head -80 || true
```

### 2. Recursively extract with Python

```python
import bz2
import gzip
import lzma
import shutil
import tarfile
import zipfile
from pathlib import Path

source = Path(r"{attachment}")
root = Path(r"{workspace}") / "nested"
root.mkdir(parents=True, exist_ok=True)
queue = [source]
seen = set()

for depth in range(6):
    next_queue = []
    for path in queue:
        if not path.is_file():
            continue
        key = str(path.resolve())
        if key in seen:
            continue
        seen.add(key)
        try:
            if zipfile.is_zipfile(path):
                target = root / f"zip-{len(seen)}"
                target.mkdir(parents=True, exist_ok=True)
                with zipfile.ZipFile(path) as archive:
                    archive.extractall(target)
                print("extracted zip", path, "->", target)
                next_queue.extend(target.rglob("*"))
                continue
            if tarfile.is_tarfile(path):
                target = root / f"tar-{len(seen)}"
                target.mkdir(parents=True, exist_ok=True)
                with tarfile.open(path) as archive:
                    archive.extractall(target)
                print("extracted tar", path, "->", target)
                next_queue.extend(target.rglob("*"))
                continue
            suffix = path.suffix.lower()
            if suffix in {".gz", ".tgz"}:
                payload = gzip.decompress(path.read_bytes())
            elif suffix == ".bz2":
                payload = bz2.decompress(path.read_bytes())
            elif suffix == ".xz":
                payload = lzma.decompress(path.read_bytes())
            else:
                continue
            target = root / f"raw-{len(seen)}"
            target.write_bytes(payload)
            print("decompressed", path, "->", target)
            next_queue.append(target)
        except Exception as exc:
            print("skip", path, type(exc).__name__, exc)
    queue = next_queue

for path in sorted(root.rglob("*")):
    if path.is_file():
        print("file", path, path.stat().st_size)
```

### 3. Scan every extracted leaf

```bash
find "{workspace}/nested" -type f -print -exec strings -a -n 4 {} \; 2>/dev/null | head -500
grep -RaoE '[A-Za-z0-9_]{2,24}\{[^}]{4,160}\}' "{workspace}/nested" 2>/dev/null | head -40 || true
```

## Expected

The innermost archive contains a text file, image, database, or flag string.

## Failure modes

- Password-protected archive: try empty/common passwords or a wordlist.
- Unsupported format: use `7z x`, `binwalk -e`, or `foremost`.
- Decompression bomb: cap extraction depth and total size before scanning.
