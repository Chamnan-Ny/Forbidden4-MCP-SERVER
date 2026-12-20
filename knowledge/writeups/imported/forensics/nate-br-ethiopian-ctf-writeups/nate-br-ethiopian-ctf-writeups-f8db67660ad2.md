# The Coverup 4 — Full Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F98EEFD4B81E0CD0`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Coverup 4 — Full Walkthrough.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Coverup%204%20—%20Full%20Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** EACAS
**Difficulty:** 

## Description

The attacker deployed ransomware on a compromised workstation, but before doing so, deleted their tools and emptied the Recycle Bin to cover their tracks. However, Windows Prefetch maintains execution artifacts in C:\Windows\Prefetch. Even after an executable is deleted, its Prefetch file remains as evidence of past execution. We were provided with a zip archive (the cover up.zip) containing a Prefetch file pulled from the workstation and asked to identify the credential-dumping tool executed by the attacker. Files: the cover up.zip → artifacts/MIMIKATZ.EXE-F084BEA4.pf Environment & prerequisites: OS: Linux Key tools: unzip, python3, strings, and the dissect.util pure-Python Microsoft XPRESS Huffman (MAM) decompression library

## Concept

The attacker deployed ransomware on a compromised workstation, but before doing so, deleted their tools and emptied the Recycle Bin to cover their tracks. However, Windows Prefetch maintains execution artifacts in C:\Windows\Prefetch. Even after an executable is deleted, its Prefetch file remains as evidence of past execution. We were provided with a zip archive (the cover up.zip) containing a Prefetch file pulled from the workstation and asked to identify the credential-dumping tool executed by the attacker. Files: the cover up.zip → artifacts/MIMIKATZ.EXE-F084BEA4.pf Environment & prerequisites: OS: Linux Key tools: unzip, python3, strings, and the dissect.util pure-Python Microsoft XPRESS Huffman (MAM) decompression library

## Objective

Reproduce the documented solution for The Coverup 4 — Full Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract the Challenge Archive
- 2. Analyze the File Format
- 3. Decompress the MAM Prefetch File
- 4. Extract Forensic Artifacts

## Tools

python, strings, file

## Phases

### exfiltration: 1. Extract the Challenge Archive

The extracted file is artifacts/MIMIKATZ.EXE-F084BEA4.pf.

```bash
unzip -o "the cover up.zip"
Archive:  the cover up.zip
   creating: artifacts/
  inflating: artifacts/MIMIKATZ.EXE-F084BEA4.pf
```

### analysis: 2. Analyze the File Format

Inspecting the raw header of MIMIKATZ.EXE-F084BEA4.pf via Python: Magic bytes MAM\x04 indicate a Windows 10/11 compressed Prefetch file. Windows uses the Microsoft XPRESS Huffman compression algorithm for MAM files.

```python
with open('artifacts/MIMIKATZ.EXE-F084BEA4.pf', 'rb') as f:
    header = f.read(16)
print(header)
# Output: b'MAM\x04bE\x00\x00\xa4\xbb\xc6\xbc\xb7\xcc\xcc\xcc'
```

### analysis: 3. Decompress the MAM Prefetch File

Using Python and the dissect.util.compression.lzxpress_huffman library, decompress the payload: Output: The SCCA header confirms a valid, uncompressed Windows Prefetch format.

```python
import struct
from dissect.util.compression import lzxpress_huffman

with open('artifacts/MIMIKATZ.EXE-F084BEA4.pf', 'rb') as f:
    data = f.read()

# Header: 4 bytes 'MAM\x04', 4 bytes uncompressed size
uncompressed_size = struct.unpack('<I', data[4:8])[0]
compressed_payload = data[8:]

# Decompress using LZ-Xpress Huffman
decompressed = lzxpress_huffman.decompress(compressed_payload)

with open('decompressed.pf', 'wb') as f:
    f.write(decompressed)

print(f"Decompressed {len(decompressed)} bytes. Header: {decompressed[:8]}")
```

**Expected:** Decompressed 17765 bytes. Header: b'\x1f\x00\x00\x00SCCA'

### exfiltration: 4. Extract Forensic Artifacts

Using strings or Python to read UTF-16LE strings from decompressed.pf: Key artifact outputs: Forensic artifact summary: Executable file name: MIMIKATZ.EXE Execution path: C:\Users\A\AppData\Local\Temp\ctf_ch4_1148861462\MIMIKATZ.EXE Prefetch hash: F084BEA4 Tool type: Mimikatz (credential dumping utility)

```bash
strings -e l decompressed.pf
```

**Expected:** MIMIKATZ.EXE
\<REDACTED_FLAG>\USERS\A\APPDATA\LOCAL\TEMP\CTF_CH4_1148861462\MIMIKATZ.EXE
\<REDACTED_FLAG>\WINDOWS\SYSTEM32\NTDLL.DLL
\<REDACTED_FLAG>\WINDOWS\SYSTEM32\KERNEL32.DLL
\DEVICE\HARDDISKVOLUME3\USERS\A\APPDATA\LOCAL\TEMP\CTF_CH4_1148861462\MIMIKATZ.EXE

## Lessons Learned

- Windows Prefetch artifacts (.pf) — located in C:\Windows\Prefetch, named -.pf, and persisting evidence of application execution even if the source .exe is wiped.
- MAM compression — starting with Windows 10, Prefetch files are compressed with XPRESS Huffman (MAM\x04); decompression is required before legacy parsers can read the SCCA structure.
- The filename alone (MIMIKATZ.EXE-F084BEA4.pf) already identifies the tool — decompression adds the execution path and loaded modules as corroborating evidence.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Coverup 4 — Full Walkthrough.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Coverup%204%20—%20Full%20Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
