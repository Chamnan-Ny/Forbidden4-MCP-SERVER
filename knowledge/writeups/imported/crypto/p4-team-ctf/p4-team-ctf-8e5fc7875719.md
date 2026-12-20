# Crazy repetition of codes (crypto, 326p, 45 solved)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1E07C452E7FF6C74`
> Repository: p4-team/ctf
> Original path: 2019-10-19-seccon/crc/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-10-19-seccon/crc/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2019 10 19 Seccon
**Difficulty:** 

## Description

Public 2019 10 19 seccon write-up for Crazy repetition of codes (crypto, 326p, 45 solved).

## Concept

Public 2019 10 19 seccon write-up for Crazy repetition of codes (crypto, 326p, 45 solved).

## Objective

Reproduce the documented solution for Crazy repetition of codes (crypto, 326p, 45 solved) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
for i in range(int("1" * 10000)):
  crc = crc32(crc, "SOME_STRING")
key += crc.to_bytes(4, byteorder='big')
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import zlib
from multiprocessing import freeze_support

from crypto_commons.brute.brute import brute
from crypto_commons.generic import long_range, long_to_bytes

def break_for_const(val):
    crc = 0
    final_i = 0
    for i in long_range(0, int("1" * 10000)):
        if i % 2 ** 24 == 0:
            print(i / 2 ** 24)
        crc = zlib.crc32(val, crc)
        if crc == 0:
            final_i = (i % 2 ** 32) + 1
            break
    missing = int("1" * 10000) % final_i
    crc = 0
    for i in long_range(0, missing):
        crc = zlib.crc32(val, crc)
    return crc % 2 ** 32

def decrypt(key):
    from Crypto.Cipher import AES
    flag = "79833173d435b6c5d8aa08f790d6b0dc8c4ef525823d4ebdb0b4a8f2090ac81e".decode("hex")
    aes = AES.new(key, AES.MODE_ECB)
    print(aes.decrypt(flag))

def main():
    results = brute(break_for_const, ["TSG", "is", "here", "at", "SECCON", "CTF!"], processes=6)
    # results = [2962998607L, 3836056187L, 2369777541L, 3007692607L, 1526093488L, 3679021396L]
    print(results)
    key = "".join(map(long_to_bytes, results))
    decrypt(key)

main()

if __name__ == '__main__':
    freeze_support()
    main()
```

## Source

- Repository: `p4-team/ctf`
- Path: `2019-10-19-seccon/crc/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2019-10-19-seccon/crc/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
