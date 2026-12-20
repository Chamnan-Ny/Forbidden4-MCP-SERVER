# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-57C13E6716C426BC`
> Repository: acisoru/ctfcup2026-quals
> Original path: reverse/mmm/solve/solve.py
> Source: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/mmm/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Ctfcup 2026 Quals
**Difficulty:** 

## Description

Solver for MMM.

The binary checks that the flag bytes form an eigenvector of a 40x40 integer
matrix stored in .rodata, then compares SHA-256 of the input with a digest.
We pull the matrix out of the ELF by its symbol, take the eigenvector for the
only real integer eigenvalue, and scale it so the first byte is 'c'.

usage: solve.py [path/to/mmm]   (defaults to the binary inside public/mmm.zip)

## Concept

Solver for MMM.

The binary checks that the flag bytes form an eigenvector of a 40x40 integer
matrix stored in .rodata, then compares SHA-256 of the input with a digest.
We pull the matrix out of the ELF by its symbol, take the eigenvector for the
only real integer eigenvalue, and scale it so the first byte is 'c'.

usage: solve.py [path/to/mmm]   (defaults to the binary inside public/mmm.zip)

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- reverse_engineering
- Python

## Tools

python, numpy

## Phases

### analysis: Review the documented script

Solver for MMM.

The binary checks that the flag bytes form an eigenvector of a 40x40 integer
matrix stored in .rodata, then compares SHA-256 of the input with a digest.
We pull the matrix out of the ELF by its symbol, take the eigenvector for the
only real integer eigenvalue, and scale it so the first byte is 'c'.

usage: solve.py [path/to/mmm]   (defaults to the binary inside public/mmm.zip)

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Solver for MMM.

The binary checks that the flag bytes form an eigenvector of a 40x40 integer
matrix stored in .rodata, then compares SHA-256 of the input with a digest.
We pull the matrix out of the ELF by its symbol, take the eigenvector for the
only real integer eigenvalue, and scale it so the first byte is 'c'.

usage: solve.py [path/to/mmm]   (defaults to the binary inside public/mmm.zip)
"""
import hashlib
import io
import struct
import sys
import zipfile
from pathlib import Path

import numpy as np
from elftools.elf.elffile import ELFFile

N = 40

def read_symbol(elf: ELFFile, name: str, size: int) -> bytes:
    symtab = elf.get_section_by_name(".symtab")
    (sym,) = symtab.get_symbol_by_name(name)
    sec = elf.get_section(sym["st_shndx"])
    off = sym["st_value"] - sec["sh_addr"] + sec["sh_offset"]
    elf.stream.seek(off)
    return elf.stream.read(size)

def main() -> None:
    if len(sys.argv) > 1:
        data = Path(sys.argv[1]).read_bytes()
    else:
        archive = Path(__file__).parent.parent / "public" / "mmm.zip"
        data = zipfile.ZipFile(archive).read("mmm")
    elf = ELFFile(io.BytesIO(data))
    raw_matrix = read_symbol(elf, "_ZL6MATRIX", N * N * 8)
    digest = read_symbol(elf, "_ZL9FLAG_HASH", 32)

    M = np.array(struct.unpack(f" 1e-6:
            continue
        vec = vecs[:, idx].real
        vec = vec / vec[0] * ord("c")
        cand = np.rint(vec).astype(int)
        if not np.allclose(vec, cand, atol=1e-6) or not all(32 <= c < 127 for c in cand):
            continue
        flag = bytes(int(c) for c in cand)
        if hashlib.sha256(flag).digest() == digest:
            print(f"eigenvalue = {vals[idx].real:.0f}")
            print(flag.decode())
            return
    raise SystemExit("no suitable eigenvector found")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/ctfcup2026-quals`
- Path: `reverse/mmm/solve/solve.py`
- Commit: `a2b908b6fc9bcf44bf3aa8bad19b1932a167929c`
- URL: https://github.com/acisoru/ctfcup2026-quals/blob/a2b908b6fc9bcf44bf3aa8bad19b1932a167929c/reverse/mmm/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
