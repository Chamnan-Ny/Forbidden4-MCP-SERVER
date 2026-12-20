---
id: challenge-aes-e3fffb
name: aes
description: Reference: https://medium.com/quick-code/aes-implementation-in-python-a82f582f51c2 We need pycryptodome for implementing AES easily. Below is a Python script for AES encryption and decryption.
category: pwn
triggers: [aes, general, unknown]
tools: [python, openssl, pycryptodome]
artifacts: [.key]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-7f468f00cd96
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# aes

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-7f468f00cd96.json` (`TECH-9C95F2F8533454BB`)
**Source validation:** `imported`

## When to use

- aes
- general
- Unknown

## Steps

### 1. Implement AES in Python

Reference: https://medium.com/quick-code/aes-implementation-in-python-a82f582f51c2 We need pycryptodome for implementing AES easily. Below is a Python script for AES encryption and decryption.

```bash
pip install pycryptodome
```

### 2. Implement AES in Python (command 2)

Reference: https://medium.com/quick-code/aes-implementation-in-python-a82f582f51c2 We need pycryptodome for implementing AES easily. Below is a Python script for AES encryption and decryption.

```python
import hashlib
from Crypto import Random
from Crypto.Cipher import AES
from base64 import b64encode, b64decode

class AESCipher(object):
	def __init__(self, key):
		# AES block size is 128 bit
		self.block_size = AES.block_size
		# Generate unique 256 bit key
		self.key = hashlib.sha256(key.encode()).digest()

	def encrypt(self, plaintext):
		plaintext = self.__pad(plaintext)
		# IV (Initialization Vector) is the same size as the block size
		iv = Random.new().read(self.block_size)
		cipher = AES.new(self.key, AES.MODE_CBC, iv)
		ciphertext = cipher.encrypt(plaintext.encode())
		return b64encode(iv + ciphertext).decode('utf-8')

	def decrypt(self, ciphertext):
		ciphertext = b64decode(ciphertext)
		iv = ciphertext[:self.block_size]
		cipher = AES.new(self.key, AES.MODE_CBC, iv)
		plaintext = cipher.decrypt(ciphertext[self.block_size:]).decode('utf-8')
		return self.__unpad(plaintext)

	# Pad a plaintext for it to be a multiple of 128 bits.
	def __pad(self, plaintext):
		num_of_bytes_to_pad = self.block_size - len(plaintext) % self.block_size
		ascii_str = chr(num_of_bytes_pad)
		pad_str = num_of_bytes_to_pad * ascii_str
		pad_plaintext = plaintext + pad_str
		return pad_plaintext

	@staticmethod
	def __unpad(plaintext):
		last_char = plaintext[len(plaintext) -1:]
		bytes_to_remove = ord(last_char)
		return plaintext[:-bytes_to_remove]
```

## Placeholders to review

`MODE_CBC`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
