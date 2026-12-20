# Ancient Encodings

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DCBAA9DA9FF71DC4`
> Repository: jon-brandy/hackthebox
> Original path: Categories/Cryptography/Ancient Encodings/README.md
> Source: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Cryptography/Ancient%20Encodings/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Your initialization sequence requires loading various programs to gain the necessary knowledge and skills for your journey. Your first task is to learn the ancient encodings used by the aliens in their communication.

## Concept

Your initialization sequence requires loading various programs to gain the necessary knowledge and skills for your journey. Your first task is to learn the ancient encodings used by the aliens in their communication.

## Objective

Reproduce the documented solution for Ancient Encodings and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- STEPS:

## Tools

python, strings, cyberchef, pycryptodome

## Phases

### analysis: STEPS:

1. First unzip the given attachment and we will get source.py and the output.txt source.py output.txt 2. In the source code, we can see the code is used to encode the flag to base64 and then encode it again to hex and the result is written in the output.txt 3. So we just need to decode the output from hex to strings and decode it again using base64 and we will get the flag. I am using cyberchef to decode the output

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

**Expected:** 0x53465243657a51784d56383361444e664d32356a4d475178626a6c664e44497a5832677a4d6a4e664e7a42664e5463306558303d

## Source

- Repository: `jon-brandy/hackthebox`
- Path: `Categories/Cryptography/Ancient Encodings/README.md`
- Commit: `cb653705b9b2151d2446632c9c22f19e97d2ae29`
- URL: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Cryptography/Ancient%20Encodings/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
