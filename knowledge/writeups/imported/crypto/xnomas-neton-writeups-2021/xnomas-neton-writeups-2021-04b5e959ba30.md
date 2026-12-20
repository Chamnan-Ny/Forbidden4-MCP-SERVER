# Weak XOR

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BCC2A13D07ACAFB1`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: Weak_XOR/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Weak_XOR/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

The source code responsible for 'encryption' is available to us in encrypt.py:

## Concept

The source code responsible for 'encryption' is available to us in encrypt.py:

## Objective

Reproduce the documented solution for Weak XOR and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- encrypt.py
- encrypt.py (command 2)
- brute.py
- brute.py (command 2)

## Tools

python, file

## Phases

### analysis: encrypt.py

The source code responsible for 'encryption' is available to us in encrypt.py:

```py
#!/usr/bin/python3
import os
flag = open('flag.txt', 'r').read().strip().encode()
key = os.urandom(6)
xored = b''
for i in range(len(flag)):
    xored += bytes([flag[i] ^ key[i % len(key)]])
print(f"Flag : {xored.hex()}")
```

### analysis: encrypt.py (command 2)

The source code responsible for 'encryption' is available to us in encrypt.py:

```py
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

### analysis: brute.py

I did this in a very heavy handed way: So to get the flag:

```py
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

### analysis: brute.py (command 2)

I did this in a very heavy handed way: So to get the flag:

```py
import os
import binascii

flag = binascii.unhexlify(b'5bbed19a19234dcbf78a3e0b4abcb5e5330721a4b5a3322a7397b5a22a')

key = b'\x15\xfb\x85\xd5WX'

xored = ''

for i in range(len(flag)):
	xored += chr(flag[i] ^ key[i % 6])
print(f"Flag : {xored}")
```

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `Weak_XOR/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/Weak_XOR/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
