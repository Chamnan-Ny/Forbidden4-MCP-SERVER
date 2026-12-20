# Bring Your Own Program — Write up (234 solves)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-AC8772AA34F417D4`
> Repository: quocbao210/UofTCTF-2026-WriteUp
> Original path: UofTCTF/Reverse/Bring Your Own Program/WRITEUP.md
> Source: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Reverse/Bring%20Your%20Own%20Program/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** UofTCTF
**Difficulty:** 

## Description

The server runs a small custom bytecode VM (an “emulator for an unknown architecture”). You send it a program as a hex string and it executes it. The VM exposes one global capability object called caps. One of the capabilities is io, which *looks* like it only lets you read files from /data/public. The real flag lives at /flag.txt, and the challenge tries to prevent you from reading it. The trick: there is a hidden unsafe file-read primitive that can read *any* absolute path, but the VM’s bytecode validator blocks direct access to it. We bypass that block by abusing a bug in the VM’s inline-cache implementation.

## Concept

The server runs a small custom bytecode VM (an “emulator for an unknown architecture”). You send it a program as a hex string and it executes it. The VM exposes one global capability object called caps. One of the capabilities is io, which *looks* like it only lets you read files from /data/public. The real flag lives at /flag.txt, and the challenge tries to prevent you from reading it. The trick: there is a hidden unsafe file-read primitive that can read *any* absolute path, but the VM’s bytecode validator blocks direct access to it. We bypass that block by abusing a bug in the VM’s inline-cache implementation.

## Objective

Reproduce the documented solution for Bring Your Own Program — Write up (234 solves) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1) Program format (what you send)
- High-level pseudo-assembly
- 6) Final payload and how to run it
- Appendix: a tiny generator (optional)

## Tools

netcat, file, radare2

## Phases

### analysis: 1) Program format (what you send)

Your input is a hex string. The server converts it to bytes and parses it like this:

Documented artifact:
byte 0: nr = number of registers (1..64)
byte 1: nc = number of constants (0..128)

then nc constants:
  0x01: Float64 (8 bytes, little-endian)
  0x02: String (u16 length little-endian, then UTF-8 bytes)

then the remaining bytes are the bytecode (max 0x4000 bytes)

### analysis: High-level pseudo-assembly

The loop is important because the inline cache is keyed by the bytecode address of the GET_METHOD instruction. We need to execute the *same* GET_METHOD twice: 1st time: create cache (returns safe F1, but we don’t call it) convert holder slots 2nd time: reuse stale cache (returns unsafe F0)

Documented artifact:
r0 = GLOBAL["caps"]
r1 = r0[3]                 ; io object
r2 = "/flag.txt"

L:
(r4,r5) = METHOD r1[10]     ; cache is created here the first time
if r3 jump CALL
DICT_CONVERT holder_of(r1,10)
r3 = 1.0
jump L

CALL:
r6 = r4.call(r5, r2)        ; r4 is now F0 because of the stale cache
return r6

### analysis: 6) Final payload and how to run it

Final hex program (send as one line): Run against the remote: It prints the flag: <REDACTED_FLAG>

```bash
printf '%s\n' 0703020400636170730209002f666c61672e74787401000000000000f03f02000020010003010201210405010a6103090070010a01030260eeff3006040501023106 | nc {target_ip} 5000
```

**Expected:** 0703020400636170730209002f666c61672e74787401000000000000f03f02000020010003010201210405010a6103090070010a01030260eeff3006040501023106

### analysis: Appendix: a tiny generator (optional)

If you want to generate the bytes yourself:

```py
import struct, binascii

nr = 7
consts = []
consts.append(b"\x02" + struct.pack("<H", 4) + b"caps")
consts.append(b"\x02" + struct.pack("<H", 9) + b"/flag.txt")
consts.append(b"\x01" + struct.pack("<d", 1.0))

code = bytes([
    0x02,0x00,0x00,          # r0 = GLOBAL["caps"]
    0x20,0x01,0x00,0x03,     # r1 = r0[3]
    0x01,0x02,0x01,          # r2 = "/flag.txt"
    0x21,0x04,0x05,0x01,0x0A,# (r4,r5)=METHOD r1[10]
    0x61,0x03,0x09,0x00,     # if r3 jump +9
    0x70,0x01,0x0A,          # DICT_CONVERT holder_of(r1,10)
    0x01,0x03,0x02,          # r3 = 1.0
    0x60,0xEE,0xFF,          # jump -18
    0x30,0x06,0x04,0x05,0x01,0x02,  # r6 = call r4 with this=r5, [r2]
    0x31,0x06,               # return r6
])

blob = bytes([nr, len(consts)]) + b"".join(consts) + code
print(binascii.hexlify(blob).decode())
```

## Source

- Repository: `quocbao210/UofTCTF-2026-WriteUp`
- Path: `UofTCTF/Reverse/Bring Your Own Program/WRITEUP.md`
- Commit: `2fa6a29f1e60a85bdb174d9b7f10e5648166675d`
- URL: https://github.com/quocbao210/UofTCTF-2026-WriteUp/blob/2fa6a29f1e60a85bdb174d9b7f10e5648166675d/UofTCTF/Reverse/Bring%20Your%20Own%20Program/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
