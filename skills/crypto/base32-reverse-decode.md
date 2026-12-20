---
name: base32-reverse-decode
description: Try Base32 forward and reversed, score printable output, and recover a reversed ticket code.
category: crypto
triggers: [base32, reversed, ticket, boarding pass, alphabet, decode, backwards]
tools: [python3, base64, strings]
artifacts: [.txt, .bin, .dat, .code, .b32]
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: tested
source_playbook: crypto-reversed-base32-code
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-secret-code-186-solves-50-points-e1ada7]
references: [skill:crypto-category-overview, skill:challenge-secret-code-186-solves-50-points-e1ada7]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
---
# Base32 forward/reverse decode

Converted from `crypto-reversed-base32-code`. Use when a code looks like
Base32 (`A-Z`, `2-7`) and the hint says it reads backwards.

## Steps

### 1. Decode both directions

```python
import base64
import re
import string
from pathlib import Path

path = Path(r"{attachment}")
text = path.read_bytes().decode("latin-1", "ignore")
tokens = re.findall(r"[A-Za-z2-7]{8,}", text)
seen = set()
for token in tokens[:300]:
    token = token.upper()
    for label, candidate in (("forward", token), ("reversed", token[::-1])):
        if candidate in seen:
            continue
        seen.add(candidate)
        padded = candidate + "=" * ((8 - len(candidate) % 8) % 8)
        try:
            raw = base64.b32decode(padded)
        except Exception:
            continue
        printable = sum(chr(byte) in string.printable for byte in raw) / max(len(raw), 1)
        if printable >= 0.8:
            print(label, len(raw), round(printable, 2), raw.decode("latin-1", "replace"))
```

### 2. Scan raw strings

```bash
strings -a -n 4 "{attachment}" 2>/dev/null | grep -aE 'flag|ctf|secret|token|\{' | head -40 || true
```

## Expected

The reversed direction decodes to readable text and the flag format.

## Failure modes

- Not Base32: try Base64, Base58, hex, or a classical cipher.
- Padding errors: pad to a multiple of 8 and retry.
- Lowercase input: uppercase before decoding.
