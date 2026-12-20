# The Coverup 04

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-613BA660C8EC5C8E`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Coverup 04.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Coverup%2004.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** EACAS
**Difficulty:** 

## Description

The attacker was careful. Before deploying the ransomware, they deleted most of their tools from the compromised system. The files are gone, and the Recycle Bin was emptied. But Windows keeps a secret record. Every time a program runs, Windows Prefetch creates a trace file in C:\Windows\Prefetch. Even after the executable is deleted, the Prefetch file remains proving the program was executed. We pulled a Prefetch file from the compromised workstation. We suspect the attacker ran a well-known credential-dumping tool. Analyze the Prefetch file to identify what was executed. Files: artifacts.zip → artifacts/MIMIKATZ.EXE-F084BEA4.pf (Windows Prefetch file, 3,850 bytes) Environment & prerequisites: OS: Linux Key tools: unzip, strings, python3 (or Rust prefetch4n6 / prefetch-core)

## Concept

Inspecting the file header: Magic bytes MAM\x04 indicate a Windows 10/11 compressed Prefetch container using Microsoft XPRESS Huffman compression. Bytes 4..8 contain the uncompressed file size (0x4562 = 17,762 bytes). Decompressing with Python (dissect.util.compression.lzxpress_huffman) or Rust (prefetch-core): The decompressed file starts with version 0x1F (Windows 11) and the SCCA signature.

## Objective

Reproduce the documented solution for The Coverup 04 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract the Challenge Archive
- 3. Header Analysis & MAM Decompression
- 3. Header Analysis & MAM Decompression (command 2)
- 4. Forensic Artifact Extraction

## Tools

python, strings, file

## Phases

### exfiltration: 1. Extract the Challenge Archive

The extracted file is artifacts/MIMIKATZ.EXE-F084BEA4.pf.

```bash
unzip -o artifacts.zip
Archive:  artifacts.zip
   creating: artifacts/
  inflating: artifacts/MIMIKATZ.EXE-F084BEA4.pf
```

### analysis: 3. Header Analysis & MAM Decompression

Inspecting the file header: Magic bytes MAM\x04 indicate a Windows 10/11 compressed Prefetch container using Microsoft XPRESS Huffman compression. Bytes 4..8 contain the uncompressed file size (0x4562 = 17,762 bytes). Decompressing with Python (dissect.util.compression.lzxpress_huffman) or Rust (prefetch-core): The decompressed file starts with version 0x1F (Windows 11) and the SCCA signature.

```python
with open('artifacts/MIMIKATZ.EXE-F084BEA4.pf', 'rb') as f:
    header = f.read(16)
print(header)
# b'MAM\x04bE\x00\x00\xa4\xbb\xc6\xbc\xb7\xcc\xcc\xcc'
```

### analysis: 3. Header Analysis & MAM Decompression (command 2)

Inspecting the file header: Magic bytes MAM\x04 indicate a Windows 10/11 compressed Prefetch container using Microsoft XPRESS Huffman compression. Bytes 4..8 contain the uncompressed file size (0x4562 = 17,762 bytes). Decompressing with Python (dissect.util.compression.lzxpress_huffman) or Rust (prefetch-core): The decompressed file starts with version 0x1F (Windows 11) and the SCCA signature.

```python
import struct
from dissect.util.compression import lzxpress_huffman

with open('artifacts/MIMIKATZ.EXE-F084BEA4.pf', 'rb') as f:
    data = f.read()

payload = data[8:]
decompressed = lzxpress_huffman.decompress(payload)

with open('decompressed.pf', 'wb') as f:
    f.write(decompressed)
```

### exfiltration: 4. Forensic Artifact Extraction

Using prefetch4n6 or extracting UTF-16LE strings: Forensic Artifact Summary:

```bash
prefetch4n6 artifacts/MIMIKATZ.EXE-F084BEA4.pf --files
MIMIKATZ.EXE  ran 1x  last 2026-06-17T19:57:47Z  from \<REDACTED_FLAG>\USERS\A\APPDATA\LOCAL\TEMP\CTF_CH4_1148861462\MIMIKATZ.EXE
  loaded files: 29
```

## Lessons Learned

- Windows Prefetch files (.pf) in C:\Windows\Prefetch remain on disk after the executable itself has been deleted and the Recycle Bin emptied, serving as definitive evidence of program execution.
- Modern Windows Prefetch files are compressed with MAM (XPRESS Huffman) and must be decompressed to analyze full execution metadata, loaded modules, and original volume paths.
- The prefetch hash and path prove the tool was executed directly from a user temporary staging directory (AppData\Local\Temp\CTF_CH4_1148861462).

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Coverup 04.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Coverup%2004.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
