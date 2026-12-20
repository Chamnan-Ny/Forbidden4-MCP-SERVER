# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-48FA283C1789B3D0`
> Repository: acisoru/GoCTF2026-TaskBased
> Original path: forensic/easy/solve/solve.py
> Source: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/forensic/easy/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** GoCTF 2026 TaskBased
**Difficulty:** 

## Description

Recover boundary-nonce exfiltrated data from the generated PCAP.

## Concept

Recover boundary-nonce exfiltrated data from the generated PCAP.

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- forensics
- Python

## Tools

python, file

## Phases

### analysis: Review the documented script

Recover boundary-nonce exfiltrated data from the generated PCAP.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Recover boundary-nonce exfiltrated data from the generated PCAP."""

from __future__ import annotations

import argparse
import base64
import re
from pathlib import Path

BOUNDARY_RE = re.compile(
    rb"POST /api/support/tickets/draft HTTP/1\.1\r\n"
    rb"(?:(?!\r\n\r\n).)*?"
    rb"Content-Type: multipart/form-data; boundary=----WebKitFormBoundary([A-Za-z0-9_-]+)\r\n",
    re.DOTALL,
)

def decode_token(token: <REDACTED_SECRET> -> bytes:
    padding = b"=" * (-len(token) % 4)
    return base64.urlsafe_b64decode(token + padding)

def recover_file(pcap_path: Path) -> bytes:
    data = pcap_path.read_bytes()
    chunks: list[bytes] = []
    for match in BOUNDARY_RE.finditer(data):
        token = <REDACTED_SECRET>
        chunks.append(decode_token(token))

    if not chunks:
        raise SystemExit("No boundary-nonce chunks found in the PCAP.")

    return b"".join(chunks)

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Extract boundary-nonce exfiltrated bytes from a PCAP.")
    parser.add_argument("pcap", type=Path, help="Input PCAP path.")
    parser.add_argument("output", type=Path, help="Recovered output file path.")
    return parser.parse_args()

def main() -> int:
    args = parse_args()
    recovered = recover_file(args.pcap)
    args.output.write_bytes(recovered)
    print(f"Recovered {len(recovered)} bytes into {args.output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/GoCTF2026-TaskBased`
- Path: `forensic/easy/solve/solve.py`
- Commit: `c9086f7e926761c9576436b6ec667acb38d60515`
- URL: https://github.com/acisoru/GoCTF2026-TaskBased/blob/c9086f7e926761c9576436b6ec667acb38d60515/forensic/easy/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
