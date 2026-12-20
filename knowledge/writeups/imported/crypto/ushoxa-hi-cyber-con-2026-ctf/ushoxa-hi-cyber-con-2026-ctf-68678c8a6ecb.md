# Cairn

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F7D275DF0E666514`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Cryptography/Cairn/Cairn.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Cairn/Cairn.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The archive contains an exact specification and challenge.json. Its historical SHA-256 was: The task defines a deterministic walk through roots of modular polynomials in: The challenge's integers require exact arbitrary-precision parsing. Python's JSON integer handling preserves them.

## Concept

The archive contains an exact specification and challenge.json. Its historical SHA-256 was: The task defines a deterministic walk through roots of modular polynomials in: The challenge's integers require exact arbitrary-precision parsing. Python's JSON integer handling preserves them.

## Objective

Reproduce the documented solution for Cairn and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Implement the serialization exactly
- 3. Complete the million-step walk
- 4. Derive and verify the flag

## Tools

python, openssl, pycryptodome

## Phases

### analysis: 1. Implement the serialization exactly

For j = a + b*i, serialize both canonical coefficients as 32-byte little-endian integers: The step index uses eight-byte big-endian encoding. Mixing those conventions changes every later step.

```python
def ser(j):
    return j[0].to_bytes(32, "little") + j[1].to_bytes(32, "little")
```

### analysis: 3. Complete the million-step walk

The original solve began with Python/FLINT, then used a native C++ implementation with GMP and OpenSSL to finish the expensive computation. Checkpoints recorded both the completed step count and the exact pair representing j. The completed checkpoint is: No shortcut or recovered private key was needed: the published deterministic process was evaluated to completion.

**Expected:** step = 1048576
a = 2951744835154356679408485058539998725114852725772335444978399055687248892073
b = 76297261829986891261504719508868871098352200233656976244600190934732692176052

### flag_recovery: 4. Derive and verify the flag

The encryption key is: The label is ASCII without a trailing newline. Decrypt the supplied ciphertext with AES-256-GCM, empty additional authenticated data, and its provided nonce and tag. This short check reproduces final-state decryption. It verifies the saved endpoint; it does not rerun the whole walk: The two input files are in ./. The original specification is preserved there too. solve.py is the Python reference solver; fast.cpp preserves the native implementation. To rerun the Python walk

```python
import base64
import hashlib
import json
from pathlib import Path
from Crypto.Cipher import AES

c = json.loads(Path("challenge.json").read_text())
step, a, b = map(int, Path("final-checkpoint.txt").read_text().split())
assert step == c["T"]
assert 0 <= a < c["p"] and 0 <= b < c["p"]
encoded = a.to_bytes(32, "little") + b.to_bytes(32, "little")
key = hashlib.sha256(encoded + b"IsogenyLabyrinth").digest()
cipher = AES.new(key, AES.MODE_GCM, nonce=base64.b64decode(c["nonce_b64"]))
flag = cipher.decrypt_and_verify(
    base64.b64decode(c["ciphertext_b64"]),
    base64.b64decode(c["tag_b64"]),
)
assert flag == b"<REDACTED_FLAG>"
print(flag.decode())
```

**Expected:** SHA256(ser(j_T) || "IsogenyLabyrinth")

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Cryptography/Cairn/Cairn.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/Cairn/Cairn.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
