---
id: challenge-easy-peasy-c049bc
name: Easy Peasy
description: We were given an nc command to run (as well as the source code, more on that later).
category: crypto
triggers: [easy peasy, xor, unknown, easy, peasy]
tools: [netcat, python, pwntools, file]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-725c28f5b275
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Easy Peasy

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-725c28f5b275.json` (`TECH-1BA98214F4767041`)
**Source validation:** `imported`

## When to use

- Easy Peasy
- xor
- Unknown

## Steps

### 1. Connecting

We were given an nc command to run (as well as the source code, more on that later).

```bash
nc mercury.picoctf.net 58913
******************Welcome to our OTP implementation!******************
This is the encrypted flag!
51124f4d194969633e4b52026f4c07513a6f4d05516e1e50536c4954066a1c57

What data would you like to encrypt?
```

### 2. Studying otp.py

At the start we have some important variables: So this gives us an offset of 32. What next? Look here: Lastly, since the "encryption" is just a xor, we can easily get the result by xoring with the key again.

```python
KEY_FILE = "key"
KEY_LEN = 50000
FLAG_FILE = "flag"
```

**Expected:** gives us an offset of 32.

### 3. Studying otp.py (command 2)

At the start we have some important variables: So this gives us an offset of 32. What next? Look here: Lastly, since the "encryption" is just a xor, we can easily get the result by xoring with the key again.

```python
def startup(key_location):
	flag = open(FLAG_FILE).read()
	kf = open(KEY_FILE, "rb").read()

	start = key_location
	stop = key_location + len(flag)

	key = kf[start:stop]
	key_location = stop

	result = list(map(lambda p, k: "{:02x}".format(ord(p) ^ k), flag, key))
	print("This is the encrypted flag!\n{}\n".format("".join(result)))

	return key_location
```

**Expected:** gives us an offset of 32.

### 4. Studying otp.py (command 3)

At the start we have some important variables: So this gives us an offset of 32. What next? Look here: Lastly, since the "encryption" is just a xor, we can easily get the result by xoring with the key again.

```python
def encrypt(key_location):
	ui = input("What data would you like to encrypt? ").rstrip()
	if len(ui) == 0 or len(ui) > KEY_LEN:
		return -1

	start = key_location # starts at 32
	stop = key_location + len(ui) # 32 + len(input)

	kf = open(KEY_FILE, "rb").read()

	if stop >= KEY_LEN: 
		stop = stop % KEY_LEN # if stop == KEY_LEN then stop = 0
		key = kf[start:] + kf[:stop] # key = [start, 0]
	else:
		key = kf[start:stop]
	key_location = stop # we want this to be 0 

	result = list(map(lambda p, k: "{:02x}".format(ord(p) ^ k), ui, key))

	print("Here ya go!\n{}\n".format("".join(result)))

	return key_location
```

**Expected:** gives us an offset of 32.

### 5. Getting padding reuse

Now we just need to construct our payload and run our script. Once we loop the pad back to zero, we need an input of length 32. Because we know the plaintext and the ciphertext, we can xor them and get the key! Then just xor with the encrypted flag and whabbam.

```python
from pwn import *

import binascii

offset = 50000 - 32

p = remote('mercury.picoctf.net', 58913)

print(p.recvline())
print(p.recvline())
encrypted_flag = p.recvline().strip()

print(encrypted_flag)

p.recvuntil('?')
p.sendline('A'*offset)

p.recvuntil('?')

p.sendline('A'*32)

p.recvline()
```

### 6. Getting padding reuse (command 2)

Now we just need to construct our payload and run our script. Once we loop the pad back to zero, we need an input of length 32. Because we know the plaintext and the ciphertext, we can xor them and get the key! Then just xor with the encrypted flag and whabbam.

```python
encoded = p.recvline().strip()

print(f'encoded input: {encoded}')

encoded = binascii.unhexlify(encoded)

print(f'unhexed input: {encoded}')
```

### 7. Getting padding reuse (command 3)

Now we just need to construct our payload and run our script. Once we loop the pad back to zero, we need an input of length 32. Because we know the plaintext and the ciphertext, we can xor them and get the key! Then just xor with the encrypted flag and whabbam.

```python
message = 'A'*32

key = []

for e in range(len(encoded)):
	key.append( ord(message[e])^encoded[e] )

print(f'[+] Found key: {key}')
```

## Placeholders to review

`OTP`, `KEY_FILE`, `KEY_LEN`, `FLAG_FILE`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
