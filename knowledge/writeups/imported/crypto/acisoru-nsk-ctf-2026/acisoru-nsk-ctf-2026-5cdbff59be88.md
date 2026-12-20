# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D6A5D152BD98F16`
> Repository: acisoru/NSK-CTF-2026
> Original path: crypto/Rubicon/solve/solve.py
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/crypto/Rubicon/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

# Для любых структур: dict, list, int, float, bool, None

## Concept

# Для любых структур: dict, list, int, float, bool, None

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- crypto

## Phases

### analysis: Review the documented script

# Для любых структур: dict, list, int, float, bool, None

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
import json
from typing import Any

def to_bytes(data: Any) -> bytes:
    """Преобразует любые данные в bytes."""
    if isinstance(data, bytes):
        return data
    if isinstance(data, str):
        return data.encode("utf-8")
    # Для любых структур: dict, list, int, float, bool, None
    return json.dumps(data, ensure_ascii=False).encode("utf-8")

def xor_bytes(a: bytes, b: bytes) -> bytes:
    """XOR двух байтовых строк (повторяет ключ, если он короче)."""
    if len(b) == 0:
        raise ValueError("Второй аргумент не может быть пустым")
    return bytes([x ^ b[i % len(b)] for i, x in enumerate(a)])

def xor_any(a: Any, b: Any) -> bytes:
    """Универсальный XOR для любых типов данных."""
    ba = to_bytes(a)
    bb = to_bytes(b)
    return xor_bytes(ba, bb)

flag = "5f4058504157494502436d02436d5006564b06434f"

for i in range(0, 256):
    print(xor_any(bytes.fromhex(flag), i).decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `crypto/Rubicon/solve/solve.py`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/crypto/Rubicon/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
