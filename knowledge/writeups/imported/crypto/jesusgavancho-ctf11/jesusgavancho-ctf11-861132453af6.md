# Ancient Encodings

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8B36B79CEBF9B1DF`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Challenges/Crypto/Ancient Encodings/index.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Crypto/Ancient%20Encodings/index.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

Public ctf 11 write-up for Ancient Encodings.

## Concept

Public ctf 11 write-up for Ancient Encodings.

## Objective

Reproduce the documented solution for Ancient Encodings and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3

## Tools

python, pycryptodome

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
from Crypto.Util.number import bytes_to_long
from base64 import b64encode
from secret import FLAG

def encode(message):
    return hex(bytes_to_long(b64encode(message)))

def main():
    encoded_flag = encode(FLAG)
    with open("output.txt", "w") as f:
        f.write(encoded_flag)

if __name__ == "__main__":
    main()
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
from Crypto.Util.number import long_to_bytes
from base64 import b64encode, b64decode

with open("output.txt", "r") as f:
    data = f.read()

data = b64decode(long_to_bytes(int(data, 16)).decode()).decode()

print(data)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Challenges/Crypto/Ancient Encodings/index.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Challenges/Crypto/Ancient%20Encodings/index.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
