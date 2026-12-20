# It's as easy as access=0000

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-4B71C09DE5A5E4DB`
> Repository: apoirrier/CTFs-writeups
> Original path: AwesomeCTF2020/Crypto/Access.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Crypto/Access.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** AwesomeCTF 2020
**Difficulty:** 

## Description

We have two different options: generate a guest token login as admin using an admin token. Guest tokens are an AES-CBC mode encryption of access=9999;expiry={expires_at}. A token is considered as an admin token if access=0000 is present in its decryption. This is a very simple example of malleability of AES-CBC (for the first block). Let's recall how AES-CBC works: it selects a random IV (Initialization Vector), then uses AES as a block cipher to encrypt data. The plaintext is split into blocks (adding padding to get a multiple of the block length), and the ciphertext is generated as follows: with c[0] being the IV. The ciphertext is c (including the IV). The decryption formula is the following: and the IV is discarded.

## Concept

Reproduce the documented solution for It's as easy as access=0000 and recover the flag.

## Objective

Reproduce the documented solution for It's as easy as access=0000 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/1 snippets parsed; none executed.

## Indicators

- Solution

## Tools

python, pycryptodome

## Phases

### exploitation: Solution

If we replace IV by IV XOR D, the corresponding first block of the plaintext will be decoded as m[0] XOR D. We can therefore XOR our IV with the corresponding values to change 9999 into 0000. When the server will decrypt our ciphertext, it will read access=0000. Flag:

```python
token = '
token = 

iv = token[:16]
ct = token[16:]

for i in range(7,11):
    iv = iv[:i] + bytes([(iv[i] ^ ord('0') ^ ord('9'))]) + iv[i+1:]

print(iv.hex())
print(ct.hex())
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `AwesomeCTF2020/Crypto/Access.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/AwesomeCTF2020/Crypto/Access.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
