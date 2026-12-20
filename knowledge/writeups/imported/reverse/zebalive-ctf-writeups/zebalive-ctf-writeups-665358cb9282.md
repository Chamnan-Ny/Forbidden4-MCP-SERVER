# Ticket4Free

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-758B62194BE61C20`
> Repository: ZebaLive/ctf-writeups
> Original path: docs/2026/bsides-vilnius/reverse/ticket4free/writeup.md
> Source: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2026/bsides-vilnius/reverse/ticket4free/writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** Unknown
**Difficulty:** 

## Description

Ticket.exe is a Windows ticket generator that writes its output to result.txt. The "lucky" code path that prints the flag is gated by the machine's computer name: the binary reads GetComputerNameA, demands an 8-character name, normalizes it to lowercase, and checks it against an embedded 8-byte target. Inverting that transform recovers the one accepted hostname, and feeding the same name into the flag decoder (or just setting it in a Wine prefix and running the binary) prints the flag.

## Concept

Reproduce the documented solution for Ticket4Free and recover the flag.

## Objective

Reproduce the documented solution for Ticket4Free and recover the flag.

## Prerequisites

- A disassembler for static triage (imports, strings, the gate logic) Python 3 to invert the byte transform and run the decoder Wine for an isolated dynamic verification

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/2 snippets parsed; none executed.

## Indicators

- Invert the transform and decode
- Sanity check with Wine
- Flag

## Tools

python, strings, file

## Phases

### exploitation: Invert the transform and decode

The same machinery that gates entry also derives the key for the flag decoder, so once I had the hostname I could reproduce the decode entirely offline: Running it prints both the accepted name and the flag:

```python
from pathlib import Path

binary = Path("Ticket.exe").read_bytes()
enc = list(binary[0x8960:0x8960 + 32])
target = list(binary[0x8980:0x8980 + 8])
perm = list(binary[0x89a0:0x89a0 + 32])

def rol8(value, count):
    count &= 7
    return ((value > (8 - count))) & 0xff

def find_hosts():
    alphabet = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_"
    matches = []

    def dfs(index, prefix, state):
        if index == 8:
            matches.append(prefix)
            return
        for char in alphabet:
            byte = ord(char)
            normalized = byte + 0x20 if 0 > 64
    return (high & 0xfffffffffffffffe) + (high >> 1)

host = find_hosts()[0].lower()
key = key_from_host(host)
out = [0] * 32

for index, position in enumerate(perm):
    left = (position * 17 + key) & 0xff
    rotate = (position - magic_div3(position) + 1) & 0xff
    right = ((0xa7 - position) & 0xff) ^ enc[index]
    out[position] = rol8(left, rotate) ^ right

print(host)
print(bytes(out).decode())
```

**Expected:** hostname
<REDACTED_FLAG>

### analysis: Sanity check with Wine

I didn't want to trust my reimplementation blindly, so I confirmed it dynamically: set the computer name to hostname inside a throwaway Wine prefix, run the real binary, and watch it write the identical flag to result.txt. Same flag, straight from the binary — case closed.

```bash
WINEPREFIX=/tmp/ticket4free-wine wine reg add \
  'HKLM\System\CurrentControlSet\Control\ComputerName\ComputerName' \
  /v ComputerName /t REG_SZ /d hostname /f
WINEPREFIX=/tmp/ticket4free-wine wine reg add \
  'HKLM\System\CurrentControlSet\Control\ComputerName\ActiveComputerName' \
  /v ComputerName /t REG_SZ /d hostname /f
WINEPREFIX=/tmp/ticket4free-wine wine ./Ticket.exe
cat result.txt
```

### flag_recovery: Flag

← Back to BSides Vilnius 2026

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `ZebaLive/ctf-writeups`
- Path: `docs/2026/bsides-vilnius/reverse/ticket4free/writeup.md`
- Commit: `dbf15d82f8ec91bab6a2e1198691d8cfe38a7516`
- URL: https://github.com/ZebaLive/ctf-writeups/blob/dbf15d82f8ec91bab6a2e1198691d8cfe38a7516/docs/2026/bsides-vilnius/reverse/ticket4free/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
