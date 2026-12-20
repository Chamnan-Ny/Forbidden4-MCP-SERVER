# extract bk

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-46654D29B03FAC66`
> Repository: project-sekai-ctf/sekaictf-2026
> Original path: reverse/Chibile/solution/extract_bk.py
> Source: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/solution/extract_bk.py
> License: GPL
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Sekaictf 2026
**Difficulty:** 

## Description

Demonstrate recovering a 32-byte baked half-key (BK) from a memory dump,
using one captured phase-1 (C, LH) pair + the alphabet oracle — no prior
knowledge of the key.

How a player gets the inputs:
  - dump:  run the obfuscated DLL/driver (the F8 packer self-decrypts at load),
           dump the module's writable/rodata image to a file. BK is a literal
           32-byte blob in there (and, after the um_attest change, it's also
           referenced by compute_dll_gate, so you can also just trace it).
  - C/LH:  do one phase 1 against the server (um_attest can be lifted from the
           live DLL via dispatch cmd 10), and read c_um/lh_um from the reply.

    python solve/extract_bk.py    

This is the verifiable part: the right 32-byte window is the one whose decrypt
is a clean secret. Run with no args for a self-test against a synthetic dump.

## Concept

Demonstrate recovering a 32-byte baked half-key (BK) from a memory dump,
using one captured phase-1 (C, LH) pair + the alphabet oracle — no prior
knowledge of the key.

How a player gets the inputs:
  - dump:  run the obfuscated DLL/driver (the F8 packer self-decrypts at load),
           dump the module's writable/rodata image to a file. BK is a literal
           32-byte blob in there (and, after the um_attest change, it's also
           referenced by compute_dll_gate, so you can also just trace it).
  - C/LH:  do one phase 1 against the server (um_attest can be lifted from the
           live DLL via dispatch cmd 10), and read c_um/lh_um from the reply.

    python solve/extract_bk.py    

This is the verifiable part: the right 32-byte window is the one whose decrypt
is a clean secret. Run with no args for a self-test against a synthetic dump.

## Objective

Use the documented extract bk script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- extract bk
- reverse_engineering
- Python

## Tools

python, file

## Phases

### analysis: Review the documented script

Demonstrate recovering a 32-byte baked half-key (BK) from a memory dump,
using one captured phase-1 (C, LH) pair + the alphabet oracle — no prior
knowledge of the key.

How a player gets the inputs:
  - dump:  run the obfuscated DLL/driver (the F8 packer self-decrypts at load),
           dump the module's writable/rodata image to a file. BK is a literal
           32-byte blob in there (and, after the um_attest change, it's also
           referenced by compute_dll_gate, so you can also just trace it).
  - C/LH:  do one phase 1 against the server (um_attest can be lifted from the
           live DLL via dispatch cmd 10), and read c_um/lh_um from the reply.

    python solve/extract_bk.py    

This is the verifiable part: the right 32-byte window is the one whose decrypt
is a clean secret. Run with no args for a self-test against a synthetic dump.

**Expected:** The script's inputs and assumptions match the target.

### exploitation: extract bk

Run the documented extract bk script with challenge-specific values.

```python
#!/usr/bin/env python3
"""Demonstrate recovering a 32-byte baked half-key (BK) from a memory dump,
using one captured phase-1 (C, LH) pair + the alphabet oracle — no prior
knowledge of the key.

How a player gets the inputs:
  - dump:  run the obfuscated DLL/driver (the F8 packer self-decrypts at load),
           dump the module's writable/rodata image to a file. BK is a literal
           32-byte blob in there (and, after the um_attest change, it's also
           referenced by compute_dll_gate, so you can also just trace it).
  - C/LH:  do one phase 1 against the server (um_attest can be lifted from the
           live DLL via dispatch cmd 10), and read c_um/lh_um from the reply.

    python solve/extract_bk.py    

This is the verifiable part: the right 32-byte window is the one whose decrypt
is a clean secret. Run with no args for a self-test against a synthetic dump.
"""
import os, sys, hmac, hashlib, struct

ALPHABET = set(b"ABCDEFGHJKLMNPQRSTUVWXYZ23456789")

def hm(k, d): return hmac.new(k, d, hashlib.sha256).digest()
def rotl8(x, n): return ((x > (8 - n))) & 0xFF
def rotr8(x, n): return ((x >> n) | (x  secret {hit[2]}  (matches planted key)")

def main():
    if len(sys.argv) == 1:
        selftest(); return
    dump = open(sys.argv[1], "rb").read()
    c, lh, kind = bytes.fromhex(sys.argv[2]), bytes.fromhex(sys.argv[3]), sys.argv[4]
    hit = find_bk(dump, c, lh, kind)
    if hit:
        print(f"[+] <REDACTED_FLAG> at +<REDACTED_FLAG>: {hit[1].hex()}\n[+] secret: <REDACTED_SECRET>")
    else:
        print("[!] no window decrypted to a clean secret (wrong dump or C/LH)")

if __name__ == "__main__":
    main()
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `project-sekai-ctf/sekaictf-2026`
- Path: `reverse/Chibile/solution/extract_bk.py`
- Commit: `e35651f972e1c4f355c18427b3063a9ac98fb2cd`
- URL: https://github.com/project-sekai-ctf/sekaictf-2026/blob/e35651f972e1c4f355c18427b3063a9ac98fb2cd/reverse/Chibile/solution/extract_bk.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
