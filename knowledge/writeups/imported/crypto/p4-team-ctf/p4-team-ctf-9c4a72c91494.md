# Beginners Luck (crypto)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F59D639510ED23E4`
> Repository: p4-team/ctf
> Original path: 2017-02-04-bitsctf/beginners_luck/README.md
> Source: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-04-bitsctf/beginners_luck/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2017 02 04 Bitsctf
**Difficulty:** 

## Description

Public 2017 02 04 bitsctf write-up for Beginners Luck (crypto).

## Concept

Public 2017 02 04 bitsctf write-up for Beginners Luck (crypto).

## Objective

Reproduce the documented solution for Beginners Luck (crypto) and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** Derp just had his first class of cryptography, and he feels really confident about his skills in this field. Can you break his algorithm and get the flag?

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
#!/usr/bin/env python

def supa_encryption(s1, s2):
    res = [chr(0)]*24
    for i in range(len(res)):
        q = ord(s1[i])
        d = ord(s2[i])
        k = q ^ d
        res[i] = chr(k)
    res = ''.join(res)
    return res

def add_pad(msg):
    L = 24 - len(msg)%24
    msg += chr(L)*L
    return msg

with open('fullhd.png','rb') as f:
    data = f.read()

data = add_pad(data)

with open('key.txt') as f:
    key = f.read()
    
enc_data = ''
for i in range(0, len(data), 24):
    enc = supa_encryption(data[i:i+24], key)
    enc_data += enc

with open('BITSCTFfullhd.png', 'wb') as f:
    f.write(enc_data)
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** 0x89, 0x50, 0x4e, 0x47, 0xd, 0xa, 0x1a, 0xa, 0x0, 0x0, 0x0, 0xd, 0x49, 0x48, 0x44, 0x52

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
from crypto_commons.generic import xor, xor_string

def main():
    with open('BITSCTFfullhd.png', 'rb') as f:
        data = f.read()
        pngheader_and_trailer = [137, 80, 78, 71, 13, 10, 26, 10, 0, 0, 0, 0xd, 0x49, 0x48, 0x44, 0x52, 0x0, 0x0, 0x7,
                                 0x80, 0x0,
                                 0x0, 0x4, 56]
        result = xor(pngheader_and_trailer, map(ord, data[:len(pngheader_and_trailer)]))
        key = "".join([chr(c) for c in result]) + ("\0" * (24 - len(pngheader_and_trailer)))

        with open('result.png', 'wb') as f:
            f.write(xor_string(data, key * (len(data) / len(key))))

main()
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
#!/usr/bin/env python

def supa_encryption(s1, s2):
    res = [chr(0)]*24
    for i in range(len(res)):
        q = ord(s1[i])
        d = ord(s2[i])
        k = q ^ d
        res[i] = chr(k)
    res = ''.join(res)
    return res

def add_pad(msg):
    L = 24 - len(msg)%24
    msg += chr(L)*L
    return msg

with open('fullhd.png','rb') as f:
    data = f.read()

data = add_pad(data)

with open('key.txt') as f:
    key = f.read()
    
enc_data = ''
for i in range(0, len(data), 24):
    enc = supa_encryption(data[i:i+24], key)
    enc_data += enc

with open('BITSCTFfullhd.png', 'wb') as f:
    f.write(enc_data)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** 0x89, 0x50, 0x4e, 0x47, 0xd, 0xa, 0x1a, 0xa, 0x0, 0x0, 0x0, 0xd, 0x49, 0x48, 0x44, 0x52

## Source

- Repository: `p4-team/ctf`
- Path: `2017-02-04-bitsctf/beginners_luck/README.md`
- Commit: `d7862e2c995fb04599a71f601d3fdababf52934b`
- URL: https://github.com/p4-team/ctf/blob/d7862e2c995fb04599a71f601d3fdababf52934b/2017-02-04-bitsctf/beginners_luck/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
