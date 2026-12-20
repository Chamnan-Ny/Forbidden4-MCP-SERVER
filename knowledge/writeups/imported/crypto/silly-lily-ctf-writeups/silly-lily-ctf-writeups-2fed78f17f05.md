# D3Spacito

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C35093478FB92C4B`
> Repository: silly-lily/CTF-Writeups
> Original path: 2026_THEMCTF/Crypto/D3Spacito/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_THEMCTF/Crypto/D3Spacito/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2026 THEMCTF
**Difficulty:** 

## Description

lowkey despacito.... Challenge Files: ques.py, output.txt

## Concept

lowkey despacito.... Challenge Files: ques.py, output.txt

## Objective

Reproduce the documented solution for D3Spacito and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Encryption
- Encryption (command 2)
- Encryption (command 3)
- Flag

## Tools

python

## Phases

### analysis: Encryption

Looking at the challenge files, ques.py encrypts the flag and output.txt is the resulting encrypted flag. First the flag is padded and then it is encrypted: For the padding function, the character * is added to the end of the plaintext until the length is divisible by 8: For the encryption function, the plaintext is encrypted using Data Encryption Standard (DES) in ECB mode and then base64 encoded:

```python
# ques.py
plaintext = pad(flag)
print(enc(plaintext, key).decode())
```

**Expected:** output.

### analysis: Encryption (command 2)

Looking at the challenge files, ques.py encrypts the flag and output.txt is the resulting encrypted flag. First the flag is padded and then it is encrypted: For the padding function, the character * is added to the end of the plaintext until the length is divisible by 8: For the encryption function, the plaintext is encrypted using Data Encryption Standard (DES) in ECB mode and then base64 encoded:

```python
# ques.py
def pad(plaintext):
    while len(plaintext) % 8 != 0:
        plaintext += b"*"
    return plaintext
```

**Expected:** output.

### analysis: Encryption (command 3)

Looking at the challenge files, ques.py encrypts the flag and output.txt is the resulting encrypted flag. First the flag is padded and then it is encrypted: For the padding function, the character * is added to the end of the plaintext until the length is divisible by 8: For the encryption function, the plaintext is encrypted using Data Encryption Standard (DES) in ECB mode and then base64 encoded:

```python
def enc(plaintext, key):
    cipher = DES.new(key, DES.MODE_ECB)
    return base64.b64encode(cipher.encrypt(plaintext))
```

**Expected:** output.

### flag_recovery: Flag

THEM?!<REDACTED_FLAG> Since DES in a symmetric-key algorithm, the same key is used for encryption and decryption and must be kept secret. However, they key is hardcoded in ques.py: We can use this key to recover the flag. First we decrypt the DES and then we unpad the flag: The dec() function base64 decodes the ciphertext and decrypts it using the DES cipher. The unpad() function removes the trailing * from the plaintext:

```python
# ques.py
key = bytes.fromhex("E1E1E1E1F0F0F0F0")
```

### flag_recovery: Flag (command 2)

THEM?!<REDACTED_FLAG> Since DES in a symmetric-key algorithm, the same key is used for encryption and decryption and must be kept secret. However, they key is hardcoded in ques.py: We can use this key to recover the flag. First we decrypt the DES and then we unpad the flag: The dec() function base64 decodes the ciphertext and decrypts it using the DES cipher. The unpad() function removes the trailing * from the plaintext:

```python
# soln.py
ciphertext = "T/tGpZNyHdhnf1oxwRmMPFcLiH//AfZdTpmYdp8daU0="
key = bytes.fromhex("E1E1E1E1F0F0F0F0")

print(unpad(dec(ciphertext=ciphertext,key=key).decode()))
```

### flag_recovery: Flag (command 3)

THEM?!<REDACTED_FLAG> Since DES in a symmetric-key algorithm, the same key is used for encryption and decryption and must be kept secret. However, they key is hardcoded in ques.py: We can use this key to recover the flag. First we decrypt the DES and then we unpad the flag: The dec() function base64 decodes the ciphertext and decrypts it using the DES cipher. The unpad() function removes the trailing * from the plaintext:

```python
# soln.py
def dec(ciphertext, key):

    cipher = DES.new(key, DES.MODE_ECB)
    return cipher.decrypt(base64.b64decode(ciphertext))
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2026_THEMCTF/Crypto/D3Spacito/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2026_THEMCTF/Crypto/D3Spacito/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
