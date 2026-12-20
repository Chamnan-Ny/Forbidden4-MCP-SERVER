# CTF Crypto - Modern Cipher Attacks (Continued) - SHA-1 Length Extension Plus AES-CBC Cookie Forgery (BSidesSF 2019)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-26C74FF63DAABC24`
> Repository: ljagiello/ctf-skills
> Original path: ctf-crypto/modern-ciphers-2.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#sha-1-length-extension-plus-aes-cbc-cookie-forgery-bsidessf-2019
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(decrypto): Cookie stores user = iv || AES-CBC(key, plaintext) plus a separate signature = SHA1(secret || decrypt(ct)) tag. The session cookie leaks the AES key (e.g. trailing 32 bytes of a base64 session blob). To forge UID 0, length-extend the signature with \nUID 0\n, decrypt the current ciphertext to learn the plaintext, append hashpump's padding + extension, re-encrypt with the known key, and send both updated user and signature.

## Concept

Apply the documented SHA-1 Length Extension Plus AES-CBC Cookie Forgery (BSidesSF 2019) technique when a challenge shows the same pattern.

## Objective

Apply the documented SHA-1 Length Extension Plus AES-CBC Cookie Forgery (BSidesSF 2019) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (decrypto): Cookie stores user = iv || AES-CBC(key, plaintext) plus a separate signature = SHA1(secret || decrypt(ct)) tag. The session cookie leaks the AES key (e.g. trailing 32 b
- SHA-1 Length Extension Plus AES-CBC Cookie Forgery (BSidesSF 2019)

## Tools

python, pycryptodome

## Phases

### analysis: Recognize SHA-1 Length Extension Plus AES-CBC Cookie Forgery (BSidesSF 2019)

(decrypto): Cookie stores user = iv || AES-CBC(key, plaintext) plus a separate signature = SHA1(secret || decrypt(ct)) tag. The session cookie leaks the AES key (e.g. trailing 32 bytes of a base64 session blob). To forge UID 0, length-extend the signature with \nUID 0\n, decrypt the current ciphertext to learn the plaintext, append hashpump's padding + extension, re-encrypt with the known key, and send both updated user and signature.

### exploitation: SHA-1 Length Extension Plus AES-CBC Cookie Forgery (BSidesSF 2019)

Apply the documented sha-1 length extension plus aes-cbc cookie forgery (bsidessf 2019) technique with challenge-specific parameters and inspect the result.

```python
import hashpumpy, binascii, base64, urllib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# Extract AES key from leaked rack.session cookie
key = base64.b64decode(urllib.unquote(cookies['rack.session'].split('--')[0]))[-32:]
user = binascii.unhexlify(cookies['user'])
iv, ct = user[:16], user[16:]

def decrypt(c): return unpad(AES.new(key, AES.MODE_CBC, iv).decrypt(c), 16)
def encrypt(p): return AES.new(key, AES.MODE_CBC, iv).encrypt(pad(p, 16))

# Length-extend signature (secret length guessed = 8)
new_sig, new_plain = hashpumpy.hashpump(cookies['signature'], decrypt(ct), b'\nUID 0\n', 8)
cookies['signature'] = new_sig
cookies['user']      = binascii.hexlify(iv + encrypt(new_plain))
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-crypto/modern-ciphers-2.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-crypto/modern-ciphers-2.md#sha-1-length-extension-plus-aes-cbc-cookie-forgery-bsidessf-2019

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
