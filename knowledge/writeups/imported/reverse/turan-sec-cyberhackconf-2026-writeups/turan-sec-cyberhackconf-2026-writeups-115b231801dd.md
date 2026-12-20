# src

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-94FAF424032173F7`
> Repository: turan-sec/cyberhackconf-2026-writeups
> Original path: rev/vaultcheck/src/solve.py
> Source: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/vaultcheck/src/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

The flag is derived by reversing the VM bytecode analysis. See write.md for the full derivation.

## Concept

The flag is derived by reversing the VM bytecode analysis. See write.md for the full derivation.

## Objective

Use the documented src script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- src
- reverse_engineering

## Tools

pwntools

## Phases

### analysis: Review the documented script

The flag is derived by reversing the VM bytecode analysis. See write.md for the full derivation.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: src

Run the documented src script with challenge-specific values.

```python
import sys as _sys; _argv = _sys.argv[:]
from pwn import *

HOST = _argv[1] if len(_argv) > 1 else '127.0.0.1'
PORT = int(_argv[2]) if len(_argv) > 2 else 4448

context.log_level = 'error'

# The flag is derived by reversing the VM bytecode analysis.
# See write.md for the full derivation.
FLAG = b"<REDACTED_FLAG>"

if HOST == 'LOCAL':
    p = process('./vaultcheck')
else:
    p = remote(HOST, PORT)

p.recvuntil(b'Password: ')
p.sendline(FLAG)
result = p.recvline(timeout=5).decode().strip()
print('[+]', result)
p.close()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `turan-sec/cyberhackconf-2026-writeups`
- Path: `rev/vaultcheck/src/solve.py`
- Commit: `dfe53e6f25be99e66c21152e77343fad0cd1f590`
- URL: https://github.com/turan-sec/cyberhackconf-2026-writeups/blob/dfe53e6f25be99e66c21152e77343fad0cd1f590/rev/vaultcheck/src/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
