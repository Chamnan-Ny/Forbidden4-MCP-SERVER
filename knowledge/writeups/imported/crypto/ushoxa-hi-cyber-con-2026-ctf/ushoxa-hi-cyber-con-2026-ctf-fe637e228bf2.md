# ChronoGrind

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-30D7448AC8A5E778`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Cryptography/ChronoGrind/ChronoGrind.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/ChronoGrind/ChronoGrind.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

The ./ folder includes the original state and encrypted flag, the modulus and seed, and the saved final value. From that folder, this check derives the key and verifies the authentication tag: This uses PyCryptodome. It checks the saved endpoint, not all nine billion transitions again.

## Concept

The ./ folder includes the original state and encrypted flag, the modulus and seed, and the saved final value. From that folder, this check derives the key and verifies the authentication tag: This uses PyCryptodome. It checks the saved endpoint, not all nine billion transitions again.

## Objective

Reproduce the documented solution for ChronoGrind and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Reproduce the completed result
- Recompute the chain

## Tools

python, openssl, pycryptodome

## Phases

### analysis: Reproduce the completed result

The ./ folder includes the original state and encrypted flag, the modulus and seed, and the saved final value. From that folder, this check derives the key and verifies the authentication tag: This uses PyCryptodome. It checks the saved endpoint, not all nine billion transitions again.

```python
from pathlib import Path
import hashlib
from Crypto.Cipher import ChaCha20_Poly1305

v = int(Path("final_v.hex").read_text().strip(), 16)
key = hashlib.sha256(v.to_bytes(256, "big")).digest()
assert key.hex() == "96156b5d6965bf3ba35616cd280de13b2f7ae6e3734772083b7faf686cdf6148"
blob = Path("flag.enc").read_bytes()
assert blob[:5] == b"CGFX\x01"
cipher = ChaCha20_Poly1305.new(key=key, nonce=blob[5:17])
flag = cipher.decrypt_and_verify(blob[33:], blob[17:33])
assert flag == b"<REDACTED_FLAG>"
print(flag.decode())
```

### analysis: Recompute the chain

The original OpenSSL implementation is preserved in ossl_grind.c. It converts the seed to Montgomery form, repeatedly squares it, saves resumable checkpoints, and converts the final result back to an ordinary integer. With an OpenSSL development environment configured, its command structure is: On the original Mac, the compiler also needed Homebrew's OpenSSL include and library paths. Use a new checkpoint filename for a new computation; the saved tool does not bind a checkpoint to a modulus and

```bash
cc -O3 ossl_grind.c -lcrypto -o ossl_grind
./ossl_grind modulus.hex seed.hex 9000000000 fresh-run.chk recomputed-final.hex
```

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Cryptography/ChronoGrind/ChronoGrind.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Cryptography/ChronoGrind/ChronoGrind.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
