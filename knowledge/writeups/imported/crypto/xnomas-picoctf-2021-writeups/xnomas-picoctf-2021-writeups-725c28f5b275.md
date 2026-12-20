# Easy Peasy

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1BA98214F4767041`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: easy_peasy/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/easy_peasy/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

We were given an nc command to run (as well as the source code, more on that later).

## Concept

We were given an nc command to run (as well as the source code, more on that later).

## Objective

Reproduce the documented solution for Easy Peasy and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Connecting
- Studying otp.py
- Studying otp.py (command 2)
- Studying otp.py (command 3)

## Tools

netcat, python, pwntools, file

## Phases

### analysis: Connecting

We were given an nc command to run (as well as the source code, more on that later).

```bash
nc mercury.picoctf.net 58913
******************Welcome to our OTP implementation!******************
This is the encrypted flag!
51124f4d194969633e4b52026f4c07513a6f4d05516e1e50536c4954066a1c57

What data would you like to encrypt?
```

### analysis: Studying otp.py

At the start we have some important variables: So this gives us an offset of 32. What next? Look here: Lastly, since the "encryption" is just a xor, we can easily get the result by xoring with the key again.

```py
KEY_FILE = "key"
KEY_LEN = 50000
FLAG_FILE = "flag"
```

**Expected:** gives us an offset of 32.

### analysis: Studying otp.py (command 2)

At the start we have some important variables: So this gives us an offset of 32. What next? Look here: Lastly, since the "encryption" is just a xor, we can easily get the result by xoring with the key again.

```py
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

### analysis: Studying otp.py (command 3)

At the start we have some important variables: So this gives us an offset of 32. What next? Look here: Lastly, since the "encryption" is just a xor, we can easily get the result by xoring with the key again.

```py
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

### analysis: Getting padding reuse

Now we just need to construct our payload and run our script. Once we loop the pad back to zero, we need an input of length 32. Because we know the plaintext and the ciphertext, we can xor them and get the key! Then just xor with the encrypted flag and whabbam.

```py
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

### analysis: Getting padding reuse (command 2)

Now we just need to construct our payload and run our script. Once we loop the pad back to zero, we need an input of length 32. Because we know the plaintext and the ciphertext, we can xor them and get the key! Then just xor with the encrypted flag and whabbam.

```py
encoded = p.recvline().strip()

print(f'encoded input: {encoded}')

encoded = binascii.unhexlify(encoded)

print(f'unhexed input: {encoded}')
```

### analysis: Getting padding reuse (command 3)

Now we just need to construct our payload and run our script. Once we loop the pad back to zero, we need an input of length 32. Because we know the plaintext and the ciphertext, we can xor them and get the key! Then just xor with the encrypted flag and whabbam.

```py
message = 'A'*32

key = []

for e in range(len(encoded)):
	key.append( ord(message[e])^encoded[e] )

print(f'[+] Found key: {key}')
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `easy_peasy/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/easy_peasy/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
