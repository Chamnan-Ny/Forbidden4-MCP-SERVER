# upyx

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C52AD845EE1E8EB0`
> Repository: silentzer0/BlackHat-MEA-Quals-2026-Writeups
> Original path: reversing/upyx/README.md
> Source: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/upyx/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** BlackHat MEA Quals 2026 · Category: Reversing · Author: FlagYard
**Difficulty:** 

## Description

Challenge.exe is a UPX-packed PyInstaller bundle (Python 3.13). Its entry script is buried under 100 nested exec(marshal.loads(zlib.decompress(base64.b85decode(...)))) layers, which finally just call into a Cython extension. There are two native modules: enhanced (the Tk GUI) and check (the verifier). The verifier holds a 960-byte target table and rebuilds the flag through six stacked transformations — a self-chained byte obfuscation, AES-128-ECB with 30 keys, a SplitMix64/starstar lane scrambler, xorshift32, a modular multiply, and a seeded Fisher–Yates permutation. Crucially, the 30 AES keys live only in the UPX-packed file — they are not present in the unpacked image. That is what the "do

## Concept

Challenge.exe is a UPX-packed PyInstaller bundle (Python 3.13). Its entry script is buried under 100 nested exec(marshal.loads(zlib.decompress(base64.b85decode(...)))) layers, which finally just call into a Cython extension. There are two native modules: enhanced (the Tk GUI) and check (the verifier). The verifier holds a 960-byte target table and rebuilds the flag through six stacked transformations — a self-chained byte obfuscation, AES-128-ECB with 30 keys, a SplitMix64/starstar lane scrambler, xorshift32, a modular multiply, and a seeded Fisher–Yates permutation. Crucially, the 30 AES keys live only in the UPX-packed file — they are not present in the unpacked image. That is what the "do

## Objective

Reproduce the documented solution for upyx and recover the flag.

## Prerequisites

- Install: python3 -m pip install pefile pycryptodome

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Recon
- 1. Recon (command 2)
- 1. Recon (command 3)
- 2. Peeling `main.pyc

## Tools

python, strings, file, uncompyle6, sage

## Phases

### recon: 1. Recon

Three sections named UPX0 / UPX1 / .rsrc is a giveaway: Strings hint at the payload: So: UPX → PyInstaller → Python 3.13. The interesting entries in the CArchive TOC: Two compiled extension modules. That is where the challenge actually lives.

```bash
file Challenge.exe
Challenge.exe: PE32+ executable for MS Windows 6.00 (GUI), x86-64, 3 sections
stat -c%s Challenge.exe
11818598
sha256sum Challenge.exe
c2e4ad099f905f53c8cdcd7fb3971da7334042a1bbf332c85b96826e8d31ac23
```

**Expected:** $ upx -d -o Challenge_unpacked.exe Challenge.exe
$ pyinstxtractor-ng Challenge_unpacked.exe
[+] Pyinstaller version: 2.1+
[+] Python version: 3.13
[+] Found 1008 files in CArchive
[+] Found 125 files in PYZ archive

### recon: 1. Recon (command 2)

Three sections named UPX0 / UPX1 / .rsrc is a giveaway: Strings hint at the payload: So: UPX → PyInstaller → Python 3.13. The interesting entries in the CArchive TOC: Two compiled extension modules. That is where the challenge actually lives.

```bash
strings -n 6 Challenge.exe | grep -iE "python|pyz"
python313.dll
PYZ.pyz
```

**Expected:** $ upx -d -o Challenge_unpacked.exe Challenge.exe
$ pyinstxtractor-ng Challenge_unpacked.exe
[+] Pyinstaller version: 2.1+
[+] Python version: 3.13
[+] Found 1008 files in CArchive
[+] Found 125 files in PYZ archive

### recon: 1. Recon (command 3)

Three sections named UPX0 / UPX1 / .rsrc is a giveaway: Strings hint at the payload: So: UPX → PyInstaller → Python 3.13. The interesting entries in the CArchive TOC: Two compiled extension modules. That is where the challenge actually lives.

Documented artifact:
main                              type=b's'  110846 -> 136289
check.cp313-win_amd64.pyd         type=b'b'   53264 -> 105472
enhanced.cp313-win_amd64.pyd      type=b'b'  109637 -> 259072

**Expected:** $ upx -d -o Challenge_unpacked.exe Challenge.exe
$ pyinstxtractor-ng Challenge_unpacked.exe
[+] Pyinstaller version: 2.1+
[+] Python version: 3.13
[+] Found 1008 files in CArchive
[+] Found 125 files in PYZ archive

### analysis: 2. Peeling `main.pyc`

There is no Python 3.13 decompiler available (uncompyle6/decompyle3 stop well before 3.13), but we do not need one — xdis can unmarshal and disassemble 3.13 bytecode. Gotcha: the extraction directory contains a struct.pyc compiled for 3.13. Running any Python tool with that directory as CWD makes import struct explode with ImportError: bad magic number in 'struct'. Always run tools from somewhere else. The module is a one-liner: …and the decoded blob is the *same thing again*. The co_filename fi

```python
import xdis.load
ver, ts, magic, co, *_ = xdis.load.load_module('main.pyc')   # magic_int = 3571 (3.13)
print(co.co_names)
# ('base64', '_6f2b1d94', 'marshal', '_2cb7e451', 'zlib', '_81a4fd20',
#  '_0fd7c1a2', 'exec', 'loads', 'decompress', 'b85decode', 'globals')
```

### analysis: 2. Peeling `main.pyc` (command 2)

There is no Python 3.13 decompiler available (uncompyle6/decompyle3 stop well before 3.13), but we do not need one — xdis can unmarshal and disassemble 3.13 bytecode. Gotcha: the extraction directory contains a struct.pyc compiled for 3.13. Running any Python tool with that directory as CWD makes import struct explode with ImportError: bad magic number in 'struct'. Always run tools from somewhere else. The module is a one-liner: …and the decoded blob is the *same thing again*. The co_filename fi

```python
exec(marshal.loads(zlib.decompress(base64.b85decode(BLOB))), globals())
```

### analysis: 2. Peeling `main.pyc` (command 3)

There is no Python 3.13 decompiler available (uncompyle6/decompyle3 stop well before 3.13), but we do not need one — xdis can unmarshal and disassemble 3.13 bytecode. Gotcha: the extraction directory contains a struct.pyc compiled for 3.13. Running any Python tool with that directory as CWD makes import struct explode with ImportError: bad magic number in 'struct'. Always run tools from somewhere else. The module is a one-liner: …and the decoded blob is the *same thing again*. The co_filename fi

```python
from xdis.unmarshal import load_code
import base64, zlib

while True:
    blobs = [k for k in c.co_consts if isinstance(k, bytes)]
    if len(blobs) != 1 or 'b85decode' not in c.co_names:
        break
    c = load_code(zlib.decompress(base64.b85decode(blobs[0])), 3571)
```

### analysis: `enhanced.cp313-win_amd64.pyd` — the GUI (259 KB)

Cython 3.2.4, exports only PyInit_enhanced. It is compiled with CYTHON_COMPRESS_STRINGS, so the Python-level constants sit in a single zlib stream (file offset 0x35be0, 7431 bytes decompressed): That table contains only *identifier* names — mangled function names (_c605a4bf, _4a7be190, _71dce4b2, _zi, …), Tk attributes (Entry, Button, Label, StringVar, showerror, showinfo, geometry, textvariable), and ctypes plumbing (windll, kernel32, ntdll, IsDebuggerPresent, RtlGetCurrentPeb, wstring_at, Stru

```python
import zlib
blob = zlib.decompressobj().decompress(open('enhanced...pyd','rb').read()[0x35be0:])
```

**Expected:** PyNumber_Xor, PyNumber_Lshift, PyNumber_Rshift, PyNumber_And, PyNumber_Or,
PyNumber_Add, PyNumber_Subtract, PyNumber_Multiply, PyNumber_FloorDivide,
PyUnicode_Concat, PyUnicode_Join, ..., PyObject_RichCompare

### analysis: `check.cp313-win_amd64.pyd` — the verifier (105 KB)

Exports only PyInit_check. It has essentially no Python-level strings; it is a data blob plus a verification routine. Its sections: The two pieces the solver needs: 960 bytes ÷ 16 bytes per character = 60 characters, which is exactly the flag length. The multipliers are the first 16 odd primes (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59) — one per grid column. All odd, therefore all invertible mod 256, which is what makes the outermost layer undoable.

**Expected:** .text   0x1000   0x170a8      .rdata  0x19000  0x11de      .data   0x1b000  0x1280
.pdata  0x1d000  0x2a0        .rsrc   0x1e000  0xf8        .reloc  0x1f000  0x40

### analysis: The key table — and the "don't rename" hint

The 30 AES-128 keys are read from the outer executable, RVA 0x9CB20, 480 bytes: 0x9CB20 falls in UPX1, in the last 0x4E0 bytes before .rsrc. And those bytes are not present in the UPX-decompressed image — verified: So the key material exists *only* in the shipped, packed file, and the checker must read its own on-disk executable (located via the PEB image path) to get it. Unpack it, repack it, or move it out from under the running process and the keys are gone — hence *"don't rename this file."*

```python
keys = [outer.get_data(0x9CB20 + 16*i, 16) for i in range(30)]
# e9c3c480d5df8ac30bfcbecace9fd511
# a5c1e6d5edf699a404b9cf82b298dddf
# f0bb7fc7d0b307aa03d08c10909508b2  ...
```

### analysis: The key table — and the "don't rename" hint (command 2)

The 30 AES-128 keys are read from the outer executable, RVA 0x9CB20, 480 bytes: 0x9CB20 falls in UPX1, in the last 0x4E0 bytes before .rsrc. And those bytes are not present in the UPX-decompressed image — verified: So the key material exists *only* in the shipped, packed file, and the checker must read its own on-disk executable (located via the PEB image path) to get it. Unpack it, repack it, or move it out from under the running process and the keys are gone — hence *"don't rename this file."*

```python
keys = pefile.PE(data=packed).get_data(0x9CB20, 480)
unpacked.find(keys)   # -> -1
```

### analysis: 4. The verification pipeline

The checker encodes the 60-character flag into the 960-byte target through six stacked stages. Every one of them is invertible, which is the whole game.

Documented artifact:
flag[i] (char)
   │  ① seeded Fisher–Yates table lookup      value = table[ord(c)]   (multiple of 257, ≤ 0xFFFF)
   ▼
value
   │  ② modular multiply + index             product = (value * factor + i) mod 2³²
   ▼
product
   │  ③ xorshift32                           payload = xorshift32(product)
   ▼
payload (u32)
   │  ④ two-lane SplitMix64 + starstar        16 bytes per character
   ▼
raw (960 bytes)
   │  ⑤ AES-128-ECB, 30 keys × 32 bytes
   ▼
ciphertext (960 bytes)
   │  ⑥ self-chained byte obfuscation
   ▼
target (960 bytes, stored in check.pyd @ 0x191F0)

### analysis: ⑥ Self-chained byte obfuscation (outermost)

The 960 bytes are treated as a 60 × 16 grid. For byte i (row, col = divmod(i, 16)) the parameters depend on previously produced ciphertext bytes, giving a CBC-like chain: Forward: target[i] = rol8((cipher[i]*multiplier + add) & 255, rot8) ^ key Because the chain feeds on the *ciphertext* (which we are recovering left to right), inversion is a simple forward sweep: pext here is the BMI2 parallel-bit-extract; it is trivially reimplemented in Python.

```python
a = prev[i-1]  if i >= 1  else 0x42
b = prev[i-17] if i >= 17 else 0x99
c = prev[i-73] if i >= 73 else 0xE7

v = a | (b > ((i & 3) * 8)) & 255          # CHECK_PARAMETER

add        = (row*11 + col*17 + 0x71) & 255
rot8       = (row + col + i) & 7
multiplier = multipliers[col]                        # odd -> invertible mod 256
```

## Source

- Repository: `silentzer0/BlackHat-MEA-Quals-2026-Writeups`
- Path: `reversing/upyx/README.md`
- Commit: `5d4a24c41fa92d292ebdf54de5c030b1b0e54f78`
- URL: https://github.com/silentzer0/BlackHat-MEA-Quals-2026-Writeups/blob/5d4a24c41fa92d292ebdf54de5c030b1b0e54f78/reversing/upyx/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
