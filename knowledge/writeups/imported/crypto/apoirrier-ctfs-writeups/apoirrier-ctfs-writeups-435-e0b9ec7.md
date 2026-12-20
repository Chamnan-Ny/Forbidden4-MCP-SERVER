# 435!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67B4235304B9CD6B`
> Repository: apoirrier/CTFs-writeups
> Original path: TMUCTF2021/Crypto/435!.md
> Source: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TMUCTF2021/Crypto/435!.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** TMUCTF 2021
**Difficulty:** 

## Description

From the Python code we see that a message has been encrypted with AES-CBC. The plaintext is known except for the last 10 characters. Moreover the key is known except for 3 bytes, so we can bruteforce the key by using our knowledge of the plaintext and ciphertext. The initialisation vector is our flag.

## Concept

Reproduce the documented solution for 435! and recover the flag.

## Objective

Reproduce the documented solution for 435! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- AES-CBC
- Recovering the key
- Recovering the key (command 2)
- Recovering the key (command 3)

## Tools

python, file, pycryptodome

## Phases

### analysis: AES-CBC

Let's first recall how AES-CBC works. Given a message m, the message is first padded so its length is a multiple of 16 bytes (the block size). It is then split in blocks padded(m) = m_0 | ... | m_n. Each block is then encrypted sequentially, with the following formula: See the figure:

Documented artifact:
c_i = AES(k, m_i XOR c_{i-1})           (1)

### exploitation: Recovering the key

We remark that in the ciphertext given, the last block is complete! Moreover we do have some part of the previous block: In particular we know the last 5 bytes of the previous block. If we plug this in equation 1, it means that: So if we know some bytes of m_n, we can bruteforce the key by trying to decrypt the last block with one possible key and checking if the decryption matches the last bytes of m_n XOR previous_block. Message has a length of 86 and 86 = 6 mod 16, which means that there will

Documented artifact:
previous_block = ************1b3*******9f43fd6634
last_block     = 1f3ef3fab2bbfc838b9ef71867c3bcbb

### exploitation: Recovering the key (command 2)

We remark that in the ciphertext given, the last block is complete! Moreover we do have some part of the previous block: In particular we know the last 5 bytes of the previous block. If we plug this in equation 1, it means that: So if we know some bytes of m_n, we can bruteforce the key by trying to decrypt the last block with one possible key and checking if the decryption matches the last bytes of m_n XOR previous_block. Message has a length of 86 and 86 = 6 mod 16, which means that there will

Documented artifact:
last_block = AES(k, m_n XOR previous_block)
Dec-AES(k, last_block) = m_n XOR previous_block

### exploitation: Recovering the key (command 3)

We remark that in the ciphertext given, the last block is complete! Moreover we do have some part of the previous block: In particular we know the last 5 bytes of the previous block. If we plug this in equation 1, it means that: So if we know some bytes of m_n, we can bruteforce the key by trying to decrypt the last block with one possible key and checking if the decryption matches the last bytes of m_n XOR previous_block. Message has a length of 86 and 86 = 6 mod 16, which means that there will

```python
from Crypto.Util.strxor import strxor
from Crypto.Cipher import AES

last_block = bytes.fromhex("1f3ef3fab2bbfc838b9ef71867c3bcbb")
last_fives_ptxt = bytes([10]*5)
last_fives_ctxt = bytes.fromhex("9f43fd6634")
last_fives = strxor(last_fives_ptxt, last_fives_ctxt)

def test_key(k):
    aes = AES.new(k, AES.MODE_ECB)
    potential = aes.decrypt(last_block)
    if potential[11:] == last_fives:
        print(k)
        exit()

for c0 in range(128):
    for c1 in range(128):
        for c2 in range(128):
            k = bytes([c0]) + b'XhN2' + bytes([c1]) + b'8d%8Slp3' + bytes([c2]) + b'v'
            test_key(k)
```

### exploitation: Recovering the IV

Now that we have the key, recovering the IV is easy, we just need to perform AES decryptions in reverse to learn the ciphertext blocks (see figure above). Flag:

```python
import hashlib
import binascii
from Crypto.Cipher import AES
from Crypto.Util.strxor import strxor

key = b"<REDACTED_VALUE>"
key_len = len(key)

def pad(message):
    padding = bytes((key_len - len(message) % key_len) * chr(key_len - len(message) % key_len), encoding='utf-8')
    return message + padding

h = hashlib.sha256(key).hexdigest()
hidden = binascii.unhexlify(h)[:10]
message = b'CBC (Cipher Blocker Chaining) is an advanced form of block cipher encryption' + hidden
ptxt = pad(message)
aes = AES.new(key, AES.MODE_ECB)

ctxt = bytes.fromhex("1f3ef3fab2bbfc838b9ef71867c3bcbb")
block = len(ptxt) - 16
while block >= 0:
    dec = aes.decrypt(ctxt)
    ctxt = strxor(dec, ptxt[block:block+16])
    block -= 16
print(ctxt)
```

## Source

- Repository: `apoirrier/CTFs-writeups`
- Path: `TMUCTF2021/Crypto/435!.md`
- Commit: `ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc`
- URL: https://github.com/apoirrier/CTFs-writeups/blob/ca4b7ee66fa70e0d950b4923dc32d0c40fba4adc/TMUCTF2021/Crypto/435!.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
