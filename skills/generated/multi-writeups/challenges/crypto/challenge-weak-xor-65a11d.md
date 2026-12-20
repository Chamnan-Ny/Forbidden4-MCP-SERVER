---
id: challenge-weak-xor-65a11d
name: Weak XOR
description: The source code responsible for 'encryption' is available to us in encrypt.py:
category: crypto
triggers: [weak xor, xor, unknown, weak]
tools: [python, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-neton-writeups-2021-04b5e959ba30
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Weak XOR

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-04b5e959ba30.json` (`TECH-BCC2A13D07ACAFB1`)
**Source validation:** `imported`

## When to use

- Weak XOR
- xor
- Unknown

## Steps

### 1. encrypt.py

The source code responsible for 'encryption' is available to us in encrypt.py:

```python
#!/usr/bin/python3
import os
flag = open('flag.txt', 'r').read().strip().encode()
key = os.urandom(6)
xored = b''
for i in range(len(flag)):
    xored += bytes([flag[i] ^ key[i % len(key)]])
print(f"Flag : {xored.hex()}")
```

### 2. encrypt.py (command 2)

The source code responsible for 'encryption' is available to us in encrypt.py:

```python
#!/usr/bin/python3
import os

"""
open the flag file, read, strip new lines and encode
"""
flag = open('flag.txt', 'r').read().strip().encode()

"""
generate a key of random 6 bytes
"""
key = os.urandom(6)
xored = b''

"""
iterate over the length of the flag 
and xor with the ith position modulo 6
"""
for i in range(len(flag)):
    xored += bytes([flag[i] ^ key[i % len(key)]])
print(f"Flag : {xored.hex()}")
```

### 3. brute.py

I did this in a very heavy handed way: So to get the flag:

```python
import os
import binascii

flag = binascii.unhexlify(b'5bbed19a19234dcbf78a3e0b4abcb5e5330721a4b5a3322a7397b5a22a')

keys = []
for i in range(2000): # to make sure we generate all 256 bytes
	temp = os.urandom(1)
	if temp not in keys:
		keys.append(temp)

for i in keys:
	xored = ''
	xored += chr(flag[5] ^ int.from_bytes(key,byteorder='big'))
	if xored == '{':
		print(f"Flag : {xored} Key 1 : {key}")
```

### 4. brute.py (command 2)

I did this in a very heavy handed way: So to get the flag:

```python
import os
import binascii

flag = binascii.unhexlify(b'5bbed19a19234dcbf78a3e0b4abcb5e5330721a4b5a3322a7397b5a22a')

key = b'\x15\xfb\x85\xd5WX'

xored = ''

for i in range(len(flag)):
	xored += chr(flag[i] ^ key[i % 6])
print(f"Flag : {xored}")
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
