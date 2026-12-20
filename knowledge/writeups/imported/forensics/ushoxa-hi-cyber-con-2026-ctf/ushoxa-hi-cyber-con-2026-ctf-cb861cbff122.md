# solve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-40F977F111017B74`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Forensics/Memory Liar/solve/solve.py
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Memory%20Liar/solve/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

Memory Liar - psscan-style carve of the fake EPROCESS records, detect the DKOM-unlinked
process, then decode its ROOT payload.   usage: python3 solve.py memory.raw

## Concept

Memory Liar - psscan-style carve of the fake EPROCESS records, detect the DKOM-unlinked
process, then decode its ROOT payload.   usage: python3 solve.py memory.raw

## Objective

Use the documented solve script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve
- forensics
- Python

## Tools

python

## Phases

### analysis: Review the documented script

Memory Liar - psscan-style carve of the fake EPROCESS records, detect the DKOM-unlinked
process, then decode its ROOT payload.   usage: python3 solve.py memory.raw

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve

Run the documented solve script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Memory Liar - psscan-style carve of the fake EPROCESS records, detect the DKOM-unlinked
process, then decode its ROOT payload.   usage: python3 solve.py memory.raw"""
import sys, struct, re
d = open(sys.argv[1], 'rb').read()
KBASE = 0x80000000                       # VA = 0x80000000 + physical offset in this synthetic dump
recs = []
for m in re.finditer(rb"[a-zA-Z0-9_]+\.exe\0", d):
    base = m.start() - 0x174             # image name lives at +0x174 in each record
    if base 9} {'name':14} {'pid':>6} {'Flink':>10} {'Blink':>10}  note")
for base, name, pid, fl, bl in recs:
    me = KBASE + base + 0xc0
    note = "UNLINKED (Flink==Blink==self -> DKOM)" if fl == bl == me else ""
    print(f"{base:#9x} {name:14} {pid:6d} {fl:#10x} {bl:#10x}  {note}")
# payload: "ROOT" | u32 pid | u32 xor key | u32 len | data
o = d.find(b"ROOT")
pid, key, ln = struct.unpack_from("<III", d, o + 4)
blob = d[o + 16:o + 16 + ln]
print(f"\nROOT blob @ {o:#x}: pid={pid} key={key:#x} len={ln}")
print("decoded:", bytes(b ^ key for b in blob).decode())
for s in (b"darkshadow", b"OP_SHADOW", b"f4k3_d3c0y"):
    i = d.find(s); j = d.rfind(b"\0", 0, i) + 1
    print(f"context @ {j:#x}:", d[j:d.find(b'\0', i)].decode())
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Forensics/Memory Liar/solve/solve.py`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Memory%20Liar/solve/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
