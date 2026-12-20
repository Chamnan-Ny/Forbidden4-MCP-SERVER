# free agentic tool

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-232D698B7C9D2CC3`
> Repository: stack1245/BlackHat-MEA-Qualification-CTF-2026
> Original path: reverse/free-agentic-tool/solve.py
> Source: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/free-agentic-tool/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** BlackHat MEA Qualification CTF 2026
**Difficulty:** 

## Description

Reproduce the free-agentic-tool recovery chain from the supplied artifacts.

## Concept

Reproduce the free-agentic-tool recovery chain from the supplied artifacts.

## Objective

Use the documented free agentic tool script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- free agentic tool
- reverse_engineering
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Reproduce the free-agentic-tool recovery chain from the supplied artifacts.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: free agentic tool

Run the documented free agentic tool script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Reproduce the free-agentic-tool recovery chain from the supplied artifacts."""

from __future__ import annotations

import argparse
import base64
import hashlib
import re
import sys
import tempfile
import zipfile
from contextlib import contextmanager
from pathlib import Path

from cryptography.hazmat.primitives import padding, serialization
from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Extracted from fagent/internal/diagnostics.sealValue in free-agent.exe.
DEBUG_ARCHIVE_KEY = bytes.fromhex(
    "6e1ac4f78b33905ed20f77a94cb821e63d9512da607ecf1b48a3590ce42db673"
)

# Packet-specific t7 stream recovered while reversing the omitted agent-side
# session transform.  The flag itself is deliberately not embedded here.
T7_STREAM = bytes.fromhex(
    "dc0ea73ea80a45a67592807bf6898ca36106349836e3005f666035a34d4cccc5"
    "c029efab16f9f96538a1268b47579910b20e7ea464c3d55f484d6acd7cea27f4"
    "dd38e411ed4bfca7ddaa76881e86a25fec771595c4860e371b7fb750c99b59f0"
    "9814"
)

EXPECTED_EXE_SHA256 = (
    "2c4ee478f695f8d509cce42e9454394bf21666c93134406c300af9c15593c06c"
)

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def find_one(root: Path, name: str) -> Path:
    matches = [path for path in root.rglob(name) if path.is_file()]
    if len(matches) != 1:
        raise ValueError(f"expected one {name!r}, found {len(matches)}")
    return matches[0]

def safe_extract(archive: Path, destination: Path) -> None:
    destination = destination.resolve()
    with zipfile.ZipFile(archive) as bundle:
        for entry in bundle.infolist():
            target = (destination / entry.filename).resolve()
            if target != destination and destination not in target.parents:
                raise ValueError(f"unsafe ZIP path: {entry.filename!r}")
        bundle.extractall(destination)

@contextmanager
def distribution(path: Path):
    if path.is_dir():
        yield path.resolve()
        return
    if not path.is_file():
        raise FileNotFoundError(path)
    with tempfile.TemporaryDirectory(prefix="free-agent-") as temporary:
        root = Path(temporary)
        safe_extract(path, root)
        yield root

def decrypt_debug_archive(path: Path) -> dict[str, bytes]:
    recovered: dict[str, bytes] = {}
    with zipfile.ZipFile(path) as archive:
        for entry in archive.infolist():
            encrypted = archive.read(entry)
            if len(encrypted)  bytes:
    if len(value) >= 128:
        raise ValueError("only short fields are needed for the handshake")
    return bytes((number  tuple[int, int]:
    value = 0
    shift = 0
    while offset  int:
    match = re.fullmatch(rb"t([0-9]+)", token)
    return int(match.group(1)) if match else -1

def recover_flag(root: Path, verbose: bool = False) -> str:
    executable = find_one(root, "free-agent.exe")
    debug_zip = find_one(root, "free-agent_session_debug.zip")
    pcap_path = find_one(root, "traffic.pcapng")

    actual_hash = sha256_file(executable)
    if actual_hash != EXPECTED_EXE_SHA256:
        raise ValueError(f"unexpected free-agent.exe SHA-256: {actual_hash}")

    debug = decrypt_debug_archive(debug_zip)
    hostname = debug["computer_name"].decode()
    username = debug["username"].decode().rsplit("\\", 1)[-1]
    identity = f"agent@{hostname}".encode()

    pcap = pcap_path.read_bytes()
    init_request = protobuf_field(1, identity) + bytes((0x12, 0x20))
    request_offset = pcap.find(init_request)
    if request_offset  None:
    root = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "input",
        nargs="?",
        type=Path,
        default=root / "challenge" / "dist.zip",
        help="path to dist.zip or its extracted directory (default: dist.zip)",
    )
    parser.add_argument("-v", "--verbose", action="store_true")
    arguments = parser.parse_args()
    with distribution(arguments.input) as root:
        sys.stdout.buffer.write(recover_flag(root, arguments.verbose).encode("ascii"))

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `stack1245/BlackHat-MEA-Qualification-CTF-2026`
- Path: `reverse/free-agentic-tool/solve.py`
- Commit: `5107c93777bb3294eaabd5caa4ee6f2b2e569b08`
- URL: https://github.com/stack1245/BlackHat-MEA-Qualification-CTF-2026/blob/5107c93777bb3294eaabd5caa4ee6f2b2e569b08/reverse/free-agentic-tool/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
