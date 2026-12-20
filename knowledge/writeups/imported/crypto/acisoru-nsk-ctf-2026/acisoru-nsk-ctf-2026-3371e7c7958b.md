# solve aes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-ACFB037DD4137DC7`
> Repository: acisoru/NSK-CTF-2026
> Original path: crypto/Techno/solve/solve_aes.py
> Source: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/crypto/Techno/solve/solve_aes.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** NSK CTF 2026
**Difficulty:** 

## Description

aes_bruteforce_iv.py # Пытаемся снять паддинг, но если не получается — просто выводим как есть # Даже ошибки можно игнорировать, но CBC обычно не падает

## Concept

aes_bruteforce_iv.py # Пытаемся снять паддинг, но если не получается — просто выводим как есть # Даже ошибки можно игнорировать, но CBC обычно не падает

## Objective

Use the documented solve aes script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- solve aes
- crypto

## Tools

pycryptodome

## Phases

### analysis: Review the documented script

aes_bruteforce_iv.py # Пытаемся снять паддинг, но если не получается — просто выводим как есть # Даже ошибки можно игнорировать, но CBC обычно не падает

**Expected:** The script's inputs and assumptions match the target.

### exploitation: solve aes

Run the documented solve aes script with challenge-specific values.

```python
# aes_bruteforce_iv.py
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad

def brute_iv_raw(ciphertext: bytes, key: bytes, iv_prefix: bytes):
    assert len(iv_prefix) == 14

    for suffix in range(0, 2**16):
        iv = iv_prefix + suffix.to_bytes(2, "big")

        try:
            cipher = AES.new(key, AES.MODE_CBC, iv)
            pt = cipher.decrypt(ciphertext)

            # Пытаемся снять паддинг, но если не получается — просто выводим как есть
            try:
                pt_unpadded = unpad(pt, AES.block_size)
            except Exception:
                pt_unpadded = pt  # оставляем как есть

            print(f"IV: {iv.hex()}  PT: {pt_unpadded}")

        except Exception as e:
            # Даже ошибки можно игнорировать, но CBC обычно не падает
            print(f"IV: {iv.hex()}  ERROR: {e}")
            continue

if __name__ == "__main__":
    key = b"oops_im_broke_it"
    iv_prefix = b"\x00" * 14

    with open("cipher.bin", "rb") as f:
        ciphertext = f.read()

    brute_iv_raw(ciphertext, key, iv_prefix)
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `acisoru/NSK-CTF-2026`
- Path: `crypto/Techno/solve/solve_aes.py`
- Commit: `137617ff65d9cad5a2bd245984a6d4d0d6d0013d`
- URL: https://github.com/acisoru/NSK-CTF-2026/blob/137617ff65d9cad5a2bd245984a6d4d0d6d0013d/crypto/Techno/solve/solve_aes.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
