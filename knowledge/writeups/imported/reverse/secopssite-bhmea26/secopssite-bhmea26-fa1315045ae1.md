# upyx -- BlackHat MEA 2026

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6886E5148D3CDAD2`
> Repository: secopssite/BHMEA26
> Original path: reversing/upyx.md
> Source: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/reversing/upyx.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Unknown
**Difficulty:** hard

## Description

A UPX-packed PyInstaller (Python 3.13) Windows app whose verifier lives in compiled Cython modules and talks to itself over named pipes. The flag is 60 chars, checked per 16-byte block against a 960-byte embedded constant. The clean solve is a Frida instrumentation oracle: hook the Python C-API calls, recover the input incrementally, and let the app's own verifier tell you when each group is correct.

## Concept

A UPX-packed PyInstaller (Python 3.13) Windows app whose verifier lives in compiled Cython modules and talks to itself over named pipes. The flag is 60 chars, checked per 16-byte block against a 960-byte embedded constant. The clean solve is a Frida instrumentation oracle: hook the Python C-API calls, recover the input incrementally, and let the app's own verifier tell you when each group is correct.

## Objective

Reproduce the documented solution for upyx -- BlackHat MEA 2026 and recover the flag.

## Prerequisites

- Install: pip3 install pyinstxtractor frida-tools && sudo apt install -y upx-ucl

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Enumeration
- Solution
- Solution (command 2)
- Flag

## Tools

python, file, frida

## Phases

### enumeration: Enumeration

Keep the file named Challenge.exe — the anti-tamper key is derived from the .exe suffix.

```bash
pip3 install pyinstxtractor frida-tools && sudo apt install -y upx-ucl
upx -d Challenge.exe -o Challenge_unpacked.exe 2>/dev/null
python3 pyinstxtractor.py Challenge.exe
#   enhanced.cp313-win_amd64.pyd (GUI)   check.cp313-win_amd64.pyd (validator)
```

### exploitation: Solution

Rather than port the obfuscated arithmetic statically, build a token oracle with Frida at the Python C-API boundary: feed a candidate, hook the calls that compare each 16-byte block, and use the per-block short-circuit to recover the 60 characters incrementally, then verify the final group.

```python
# conceptually (Frida Python C-API hook):
CHARSET = "abcdefghijklmnopqrstuvwxyz0123456789_{}"
flag = ""
for pos in range(60):
    for c in CHARSET:
        submit(flag + c + filler)          # drive the real verifier
        if blocks_matched() > pos:          # hooked comparison advanced one block
            flag += c; break
# default successful output is just the flag
```

### exploitation: Solution (command 2)

Rather than port the obfuscated arithmetic statically, build a token oracle with Frida at the Python C-API boundary: feed a candidate, hook the calls that compare each 16-byte block, and use the per-block short-circuit to recover the 60 characters incrementally, then verify the final group.

```bash
python solve.py        # instruments a temp copy of Challenge.exe and prints the flag
```

### flag_recovery: Flag

(This is a static flag — the word-based content is the same for everyone, unlike the instance-backed challenges' md5 flags.)

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `secopssite/BHMEA26`
- Path: `reversing/upyx.md`
- Commit: `7e278d8e33cd04d0400bafc796f344bdaf561650`
- URL: https://github.com/secopssite/BHMEA26/blob/7e278d8e33cd04d0400bafc796f344bdaf561650/reversing/upyx.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
