# htb

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BA2A798817F37C11`
> Repository: hackthebox/cyber-apocalypse-ctf-2026
> Original path: forensics/Force Push/htb/solve.py
> Source: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/forensics/Force%20Push/htb/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Cyber Apocalypse CTF 2026
**Difficulty:** 

## Description

Force Push -- solver.

The bad commit was rewritten out of the branch and the reflog was expired, but
it was never garbage-collected, so it survives as a dangling loose object.

This does not rely on the `git` binary: it walks .git/objects/, inflates every
loose object (each is zlib(b" \0" + payload)), and greps for the flag.

## Concept

Force Push -- solver.

The bad commit was rewritten out of the branch and the reflog was expired, but
it was never garbage-collected, so it survives as a dangling loose object.

This does not rely on the `git` binary: it walks .git/objects/, inflates every
loose object (each is zlib(b" \0" + payload)), and greps for the flag.

## Objective

Use the documented htb script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- htb
- forensics
- Python
- Git

## Tools

python, git

## Phases

### analysis: Review the documented script

Force Push -- solver.

The bad commit was rewritten out of the branch and the reflog was expired, but
it was never garbage-collected, so it survives as a dangling loose object.

This does not rely on the `git` binary: it walks .git/objects/, inflates every
loose object (each is zlib(b" \0" + payload)), and greps for the flag.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: htb

Run the documented htb script with challenge-specific values.

```python
#!/usr/bin/env python3
"""
Force Push -- solver.

The bad commit was rewritten out of the branch and the reflog was expired, but
it was never garbage-collected, so it survives as a dangling loose object.

This does not rely on the `git` binary: it walks .git/objects/, inflates every
loose object (each is zlib(b" \\0" + payload)), and greps for the flag.
"""
import os
import re
import zlib

OBJDIR = "crownspire-deploy/.git/objects"
FLAG_RE = re.compile(rb"HTB\{[^}]+\}")

def main():
    for sub in os.listdir(OBJDIR):
        d = os.path.join(OBJDIR, sub)
        if len(sub) != 2 or not os.path.isdir(d):
            continue
        for name in os.listdir(d):
            with open(os.path.join(d, name), "rb") as f:
                raw = zlib.decompress(f.read())
            payload = raw[raw.find(b"\0") + 1:]
            m = FLAG_RE.search(payload)
            if m:
                print(sub + name, m.group(0).decode())

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `hackthebox/cyber-apocalypse-ctf-2026`
- Path: `forensics/Force Push/htb/solve.py`
- Commit: `9f0a3510866870cff3447ad1a21645c1c911d753`
- URL: https://github.com/hackthebox/cyber-apocalypse-ctf-2026/blob/9f0a3510866870cff3447ad1a21645c1c911d753/forensics/Force%20Push/htb/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
