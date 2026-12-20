# Snapfile

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-09873C69798F0828`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Reverse Engineering/Snapfile/Snapfile.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Snapfile/Snapfile.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `decompilation`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The original snaptool printed this flag when given the constructed valid.snap; the recovered label's SHA-256 also matched the embedded digest.

## Concept

The original snaptool printed this flag when given the constructed valid.snap; the recovered label's SHA-256 also matched the embedded digest.

## Objective

Reproduce the documented solution for Snapfile and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Result
- Construct and verify

## Tools

python, file

## Phases

### analysis: Result

The original snaptool printed this flag when given the constructed valid.snap; the recovered label's SHA-256 also matched the embedded digest.

**Expected:** <REDACTED_FLAG>

### analysis: Construct and verify

Run the following in a directory containing the original executable: Then run ./snaptool valid.snap. The offsets above are specific to the challenge executable, not a general Crystal file format.

```python
from pathlib import Path
import hashlib, struct

blob = bytearray(b'SNAP' + struct.pack(
    '>HBBQ6I', 2, 3, 0, 0x534e41502d4c4e47,
    40, 16, 56, 32, 88, 8) + bytes(56))
h = 0x1357bdf02468ace1
for value in blob[8:96]:
    h = ((h + value) * 0xd1b54a32d192ed03) & ((1 > 29
blob += struct.pack('>Q', h ^ 88)
Path('valid.snap').write_bytes(blob)

# Independently recover the embedded label for this exact supplied binary.
raw = Path('snaptool').read_bytes()
encrypted = raw[0x5d740:0x5d760] + bytes.fromhex('e3073fe8d92dd49440dd1e147814')
seed = hashlib.sha256(blob[:40]).digest()
stream = b''.join(hashlib.sha256(seed + struct.pack('>I', i)).digest()
                  for i in range(2))
flag = bytes(a ^ b for a, b in zip(encrypted, stream))
assert hashlib.sha256(flag).digest() == raw[0x5d760:0x5d780]
print(flag.decode())
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Reverse Engineering/Snapfile/Snapfile.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Reverse%20Engineering/Snapfile/Snapfile.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
