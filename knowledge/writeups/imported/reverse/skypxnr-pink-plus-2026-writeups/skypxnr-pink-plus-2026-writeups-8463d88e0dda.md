# Analysis & Reverse Engineering Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3FB9654422550F21`
> Repository: skypxnr/pink-plus-2026-writeups
> Original path: Reversing/TNS-2.md
> Source: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/Reversing/TNS-2.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `obfuscation`
**Platform:** Unknown
**Difficulty:** 

## Description

The header starts with the magic *TIMLP0500, and the directory ends with the signature TIPD. Underneath, it is a modified PK-ZIP archive with two entries: Document.xml and Problem1.xml. Both entries use compression method 0x000D (Method 13), a TI-specific method, so a normal unzip fails.

## Concept

The challenge TNS 2 (Category: calculator, Author: admin5559, 50 points, Description: *"I did some Painting... on my calculator"*) provides one file: tns2_pink.tns.

## Objective

Reproduce the documented solution for Analysis & Reverse Engineering Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Method 13 unpacking
- 2. The Red Herring vs. The Real "Painting"
- 2. The Red Herring vs. The Real "Painting" (command 2)
- 2. The Red Herring vs. The Real "Painting" (command 3)

## Tools

python, strings, file

## Phases

### analysis: Method 13 unpacking

Method 13 is a layered construct: 1. 40-byte header: encrypted with 3DES-ECB using a fixed TI master key: 79 c4 e0 f4 5e ef 7a 5b 70 13 7a 57 c2 fd 3d 2c c2 70 7c c1 ad 2f 15 75. Decrypting it yields the marker TIEN0100, a block size of 0x400, a counter seed and 21 bytes of packed key material (three 7-byte chunks, expanded to a 24-byte 3DES key with DES parity bits). 2. Payload stream: encrypted in a counter mode. For each 8-byte block, the keystream is 3DES(key, 00 00 00 00 || (seed + block_in

```python
import zlib, struct
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

HK = bytes([0x79,0xc4,0xe0,0xf4,0x5e,0xef,0x7a,0x5b,0x70,0x13,0x7a,0x57,
            0xc2,0xfd,0x3d,0x2c,0xc2,0x70,0x7c,0xc1,0xad,0x2f,0x15,0x75])

def tdes(k):
    c = Cipher(algorithms.TripleDES(k), modes.ECB())
    return c.encryptor(), c.decryptor()

def parity(b):
    r = b & 0xfe
    return r | 1 if bin(r).count("1") % 2 == 0 else r

def expand(b):                       # 7 bytes -> 8 key bytes (DES parity)
    raw = [b[0]&0xfe, ((b[1]>>1)&0x7e)|((b[0]>2)&0x3e)|((b[1]>3)&0x1e)|((b[2]>4)&0x0e)|((b[3]>5)&0x06)|((b[4]>6)&0x02)|((b[5] TIXC token stream
```

**Expected:** the result is a raw DEFLATE stream (zlib.

### analysis: 2. The Red Herring vs. The Real "Painting"

In Problem1.xml, an off-screen text object contains: This is a fake flag meant to trap anyone who just dumps strings from the decoded file. The prompt says *"I did some Painting... on my calculator"*. The geometry widget holds: 63 vertices 45 lines (each references two point ids) 2 labels that are part of the real picture: g_ and S_ca Plotting every segment (point id -> x,y) in matplotlib shows hand-drawn letters: The two text labels are placed between the drawn letters. Overlaying their coordin

Documented artifact:
 ... <REDACTED_FLAG> ...

**Expected:** shows hand-drawn letters: The two text labels are placed between the drawn letters.

### analysis: 2. The Red Herring vs. The Real "Painting" (command 2)

In Problem1.xml, an off-screen text object contains: This is a fake flag meant to trap anyone who just dumps strings from the decoded file. The prompt says *"I did some Painting... on my calculator"*. The geometry widget holds: 63 vertices 45 lines (each references two point ids) 2 labels that are part of the real picture: g_ and S_ca Plotting every segment (point id -> x,y) in matplotlib shows hand-drawn letters: The two text labels are placed between the drawn letters. Overlaying their coordin

Documented artifact:
Row 1:   [ P ] [ I ] [ N ] [ K ] [ { ] [ f ] [ L ]
Row 2:   [ A ]  "g_"  [ t ] [ n ]  "S_ca"  [ l ] [ c ] [ } ]

**Expected:** shows hand-drawn letters: The two text labels are placed between the drawn letters.

### analysis: 2. The Red Herring vs. The Real "Painting" (command 3)

In Problem1.xml, an off-screen text object contains: This is a fake flag meant to trap anyone who just dumps strings from the decoded file. The prompt says *"I did some Painting... on my calculator"*. The geometry widget holds: 63 vertices 45 lines (each references two point ids) 2 labels that are part of the real picture: g_ and S_ca Plotting every segment (point id -> x,y) in matplotlib shows hand-drawn letters: The two text labels are placed between the drawn letters. Overlaying their coordin

Documented artifact:
P I N K {  f L A  g_  t n  S_ca  l c  }
-> <REDACTED_FLAG>

**Expected:** shows hand-drawn letters: The two text labels are placed between the drawn letters.

### flag_recovery: Flag

(The S of the text label S_ca is uppercase in the file. If the platform rejects it, try the all-lowercase variant <REDACTED_FLAG>.) Challenge file (tns2_pink.tns) belongs to the PINK+ CTF authors and is not included. Writeup published after the competition, in line with the event's rules. Challenge by admin5559, PINK+ CTF 2026 (ctf.pink.bayern).*

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `skypxnr/pink-plus-2026-writeups`
- Path: `Reversing/TNS-2.md`
- Commit: `a458e02e203cd2520c62096ad61750a10c2abf16`
- URL: https://github.com/skypxnr/pink-plus-2026-writeups/blob/a458e02e203cd2520c62096ad61750a10c2abf16/Reversing/TNS-2.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
