# Double DES

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17C1FCB001AF5909`
> Repository: apoirrier/CTFs-writeups
> Original path: PicoCTF/Crypto/DoubleDes.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Crypto/DoubleDes.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** picoCTF
**Difficulty:** 

## Description

We get the flag encrypted using Double DES, meaning that given two DES keys k1 and k2, a message m is encrypted with DES(k1, DES(k2, m)). In this instance, keys are much more simple and are composed of 6 random digits plus 2 spaces, so the key space is relatively small. Moreover we get access to an encryption oracle: we get the encryption of any message we want to provide.

## Concept

Reproduce the documented solution for Double DES and recover the flag.

## Objective

Reproduce the documented solution for Double DES and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Implementation

## Tools

netcat, python, file, pycryptodome

## Phases

### analysis: Implementation

We implement this attack in Python, using the oracle provided to get one instance of a known encryption: Flag:

```python
FLAG = binascii.unhexlify("f43b78da788332852d43032ed02eba7421f879b6b7fdddf33ac4bd5c6db1d01da98bdfe10a838374")
MSG = pad(binascii.unhexlify("00").decode())
CTXT = binascii.unhexlify("627fa67e59022fd9")

def double_decrypt(k1, k2):
    cipher2 = DES.new(k2, DES.MODE_ECB)
    cipher1 = DES.new(k1, DES.MODE_ECB)
    middle = cipher2.decrypt(FLAG)
    ptxt = cipher1.decrypt(middle)
    return ptxt

all_ctxt = {}
all_ptxt = {}

for i in itertools.product(string.digits, repeat=6):
    k = pad("".join(i))
    cipher = DES.new(k, DES.MODE_ECB)
    ctxt = cipher.encrypt(MSG)
    if ctxt in all_ptxt:
        print("Found it!")
        print(double_decrypt(k, all_ptxt[ctxt]))
        break
    all_ctxt[ctxt] = k
    ptxt = cipher.decrypt(CTXT)
    if ptxt in all_ctxt:
        print("Found it!")
        print(double_decrypt(all_ctxt[ptxt], k))
        break
    all_ptxt[ptxt] = k
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `PicoCTF/Crypto/DoubleDes.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/PicoCTF/Crypto/DoubleDes.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
