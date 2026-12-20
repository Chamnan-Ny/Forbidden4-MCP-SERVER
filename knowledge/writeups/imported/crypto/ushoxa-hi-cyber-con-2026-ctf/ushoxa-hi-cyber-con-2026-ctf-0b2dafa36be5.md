# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1B20A076866EBF55`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: steg/Paper Trail/solve/solve.py
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Paper%20Trail/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Paper Trail - data hidden in TJ kerning numbers of invisible (3 Tr) text streams,
AES-128-CBC with key=/ID[0], IV=/ID[1] from the PDF trailer.
usage: python3 solve.py chall.pdf outdir     (needs mutool + python 'cryptography')

## Concept

Paper Trail - data hidden in TJ kerning numbers of invisible (3 Tr) text streams,
AES-128-CBC with key=/ID[0], IV=/ID[1] from the PDF trailer.
usage: python3 solve.py chall.pdf outdir     (needs mutool + python 'cryptography')

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- crypto
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Paper Trail - data hidden in TJ kerning numbers of invisible (3 Tr) text streams,
AES-128-CBC with key=/ID[0], IV=/ID[1] from the PDF trailer.
usage: python3 solve.py chall.pdf outdir     (needs mutool + python 'cryptography')

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Paper Trail - data hidden in TJ kerning numbers of invisible (3 Tr) text streams,
AES-128-CBC with key=/ID[0], IV=/ID[1] from the PDF trailer.
usage: python3 solve.py chall.pdf outdir     (needs mutool + python 'cryptography')"""
import re, subprocess, sys, os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
pdf, out = sys.argv[1], sys.argv[2]
clean = os.path.join(out, "chall_decompressed.pdf")
subprocess.run(["mutool", "clean", "-d", pdf, clean], check=True)
raw = open(clean, "rb").read()

ids = re.search(rb"/ID\s*\[\s*\s*", raw)
key, iv = bytes.fromhex(ids.group(1).decode()), bytes.fromhex(ids.group(2).decode())
print("trailer /ID[0] (key):", key.hex()); print("trailer /ID[1] (iv) :", iv.hex())

rows = []
for m in re.finditer(rb"(\d+) 0 obj\s*]*?/Length \d+[^>]*?>>\s*stream\r?\n(.*?)endstream", raw, re.S):
    body = m.group(2)
    if b"3 Tr" not in body: continue                    # invisible-text streams only
    arrs = [list(map(int, re.findall(rb"-?\d+", a))) for a in re.findall(rb"\[([^\]]*)\]\s*TJ", body)]
    open(os.path.join(out, f"<REDACTED_FLAG>.txt"), "wb").write(body)
    longest = max(arrs, key=len)
    print(f"obj {m.group(1).decode()}: {len(arrs)} TJ rows, longest={len(longest)} values")
    if len(longest) > 2 * sorted(map(len, arrs))[-2] or len(arrs) == 1:   # one row much longer than the rest
        rows.append(longest)
payload = bytes(sum((r[2:] for r in rows if all(0 <= v < 256 for v in r[2:])), []))
print("payload bytes:", len(payload))
pt = Cipher(algorithms.AES(key), modes.CBC(iv)).decryptor().update(payload[:len(payload)//16*16])
print("plaintext:", pt)
assert pt[:4] == b"CTF1"
n = pt[5]; print("flag:", pt[6:6+n].decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `steg/Paper Trail/solve/solve.py`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/steg/Paper%20Trail/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
