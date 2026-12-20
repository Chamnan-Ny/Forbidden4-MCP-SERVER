# xorxorxor

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BDB4822D5A72D4C4`
> Repository: jon-brandy/hackthebox
> Original path: Categories/Cryptography/xorxorxor/README.md
> Source: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Cryptography/xorxorxor/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Unknown
**Difficulty:** 

## Description

1. First, unzip the .zip file given. RESULT 2. Strings the .txt file. RESULT 3. It must be the encrypted flag. 4. Now let's analyze the python script. THE SCRIPT 5. Based from the script, we can conclude that each character will be XOR with each character of the key. 6. Not only that, we know that the length of the key is 4 characters. 7. We can assume that the 4 characters is <REDACTED_FLAG>

## Concept

1. First, unzip the .zip file given. RESULT 2. Strings the .txt file. RESULT 3. It must be the encrypted flag. 4. Now let's analyze the python script. THE SCRIPT 5. Based from the script, we can conclude that each character will be XOR with each character of the key. 6. Not only that, we know that the length of the key is 4 characters. 7. We can assume that the 4 characters is <REDACTED_FLAG>

## Objective

Reproduce the documented solution for xorxorxor and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- STEPS:
- STEPS: (command 2)
- FLAG

## Tools

python, strings, file, dcode

## Phases

### analysis: STEPS:

1. First, unzip the .zip file given. RESULT 2. Strings the .txt file. RESULT 3. It must be the encrypted flag. 4. Now let's analyze the python script. THE SCRIPT 5. Based from the script, we can conclude that each character will be XOR with each character of the key. 6. Not only that, we know that the length of the key is 4 characters. 7. We can assume that the 4 characters is <REDACTED_FLAG>

```py
#!/usr/bin/python3
import os
flag = open('flag.txt', 'r').read().strip().encode()

class XOR:
    def __init__(self):
        self.key = os.urandom(4)
    def encrypt(self, data: bytes) -> bytes:
        xored = b''
        for i in range(len(data)):
            xored += bytes([data[i] ^ self.key[i % len(self.key)]])
        return xored
    def decrypt(self, data: bytes) -> bytes:
        return self.encrypt(data)

def main():
    global flag
    crypto = XOR()
    print ('Flag:', crypto.encrypt(flag).hex())

if __name__ == '__main__':
    main()
```

### analysis: STEPS: (command 2)

1. First, unzip the .zip file given. RESULT 2. Strings the .txt file. RESULT 3. It must be the encrypted flag. 4. Now let's analyze the python script. THE SCRIPT 5. Based from the script, we can conclude that each character will be XOR with each character of the key. 6. Not only that, we know that the length of the key is 4 characters. 7. We can assume that the 4 characters is <REDACTED_FLAG>

Documented artifact:
H in hex -> 48 (base16)
xor 48 with 13 -> 5b

T -> 54
xor 54 with 4a -> 1e

B -> 42
xor 42 with f6 -> b4

{ -> 7B
xor 7B with e1 -> 9a

I used this online tools to calculate the xor -> https://xor.pw/#

The key is -> 5b1eb49a

### flag_recovery: FLAG

Perform the documented FLAG step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jon-brandy/hackthebox`
- Path: `Categories/Cryptography/xorxorxor/README.md`
- Commit: `cb653705b9b2151d2446632c9c22f19e97d2ae29`
- URL: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Cryptography/xorxorxor/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
