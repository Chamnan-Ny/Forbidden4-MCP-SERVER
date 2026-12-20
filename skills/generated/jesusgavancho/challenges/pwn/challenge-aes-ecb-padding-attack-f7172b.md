---
id: challenge-aes-ecb-padding-attack-f7172b
name: aes ecb padding attack
description: The following Python script encrypts 'arbitrary plaintext' + FLAG with AES-ECB mode. Assume that we don't know the secret key and FLAG text. Our challenge is to find the FLAG text. Although we don't know the secret key, we can find the FLAG by exploiting how EBC mode works and padding mechanism.
category: pwn
triggers: [aes ecb padding attack, general, unknown, aes, ecb, padding, attack]
tools: [python, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-477632a1303b
source_type: challenge
version: 1.0.0
level: advanced
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# aes ecb padding attack

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-477632a1303b.json` (`TECH-7F3FB31B0A2D8E04`)
**Source validation:** `imported`

## When to use

- aes ecb padding attack
- general
- Unknown

## Steps

### 1. How It Works

In ECB mode, plaintext is separated into each block with fixed size (e.g. 16, 32, etc.) and encrypt individually, then each block will be concatenated at the end. Below is the flow. If we input a plaintext which cannot be separated the same size e.g. 31 characters string (1-byte is missing) as below, the plaintext needs to be padded for adjusting the byte size before separating. As above, we can read each encrypted block (ENC(1111111111111111) and ENC(111111111111111\x01)) from the encrypted tex

```python
# 1. Input plaintext ('1'*32) to encrypt
11111111111111111111111111111111

# 2. Separate into each block with 16-bytes size
1111111111111111 1111111111111111

# 3. Encrypt each block
ENC(1111111111111111) ENC(1111111111111111)

# 4. Concatenate each encrypted block
ENC(1111111111111111)+ENC(1111111111111111)

# 5. Convert to hex at the end for the output
HEX(ENC(1111111111111111)+ENC(1111111111111111))
```

### 2. How It Works (command 2)

In ECB mode, plaintext is separated into each block with fixed size (e.g. 16, 32, etc.) and encrypt individually, then each block will be concatenated at the end. Below is the flow. If we input a plaintext which cannot be separated the same size e.g. 31 characters string (1-byte is missing) as below, the plaintext needs to be padded for adjusting the byte size before separating. As above, we can read each encrypted block (ENC(1111111111111111) and ENC(111111111111111\x01)) from the encrypted tex

```python
# 1. Input plaintext ('1'*31) to encrypt  32 bytes)
1111111111111111111111111111111\x01

# 3. Separate it into each block with 16-bytes size
1111111111111111 111111111111111\x01

# 4. Encrypt each block
ENC(1111111111111111) ENC(111111111111111\x01)

# 5. Concatenate each encrypted text
ENC(1111111111111111)+ENC(111111111111111\x01)

# 6. Convert to hex at the end
HEX(ENC(1111111111111111)+ENC(111111111111111\x01))
```

### 3. How It Works (command 3)

In ECB mode, plaintext is separated into each block with fixed size (e.g. 16, 32, etc.) and encrypt individually, then each block will be concatenated at the end. Below is the flow. If we input a plaintext which cannot be separated the same size e.g. 31 characters string (1-byte is missing) as below, the plaintext needs to be padded for adjusting the byte size before separating. As above, we can read each encrypted block (ENC(1111111111111111) and ENC(111111111111111\x01)) from the encrypted tex

```python
# ENC(block1) ENC(block2) ENC(block3) ...
10051f1ff9987235 98f9c701e7500cf4 0d2b81c920b42a89 054d01bc5ccf8eab ba37248efc4d894e c7b0f3499a478699 5ccdf3f5dff54477 8460b5acf8c2f931
```

### 4. Exploitation (Example Challenge)

The following Python script encrypts 'arbitrary plaintext' + FLAG with AES-ECB mode. Assume that we don't know the secret key and FLAG text. Our challenge is to find the FLAG text. Although we don't know the secret key, we can find the FLAG by exploiting how EBC mode works and padding mechanism.

```python
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad

key = b'????????????????' # Unknown 16-byte key
FLAG = b'<REDACTED_FLAG>' # Unknown flag

def encrypt(plaintext):
	padded = pad(plaintext + FLAG, 16)
	cipher = AES.new(key, AES.MODE_ECB)

	ciphertext = cipher.encrypt(padded)
	return ciphertext.hex()

plaintext = b'hello' # Arbitrary text
print(encrypt(plaintext))
```

### 5. 1. Manipulate Plaintext

Since this script adds the unknown FLAG text to our plaintext as follow. If we input 31-bytes string ('1' \* 31), the string will be padded and separated into each block with 16-bytes size. As a result, the middle block will be '111111111111111F'. At this point, try to input the string ('1' \* 31 + 'F') as plaintext. What will be the each block? As above, the middle block ('111111111111111F') will be the same as the previous one. It means that our first input ('1' \* 31) and the second input ('1

```python
# Our plaintext 'test' + '<REDACTED_FLAG>'
<REDACTED_FLAG>
```

### 6. 1. Manipulate Plaintext (command 2)

Since this script adds the unknown FLAG text to our plaintext as follow. If we input 31-bytes string ('1' \* 31), the string will be padded and separated into each block with 16-bytes size. As a result, the middle block will be '111111111111111F'. At this point, try to input the string ('1' \* 31 + 'F') as plaintext. What will be the each block? As above, the middle block ('111111111111111F') will be the same as the previous one. It means that our first input ('1' \* 31) and the second input ('1

```python
# 1. Our plaintext ('1'*31) + '<REDACTED_FLAG>'
1111111111111111111111111111111FLAG{unknown}

# 2. Separate it into each block with 16-bytes. The last string is padded to 16-bytes.
1111111111111111 111111111111111F <REDACTED_FLAG>\x04\x04\x04\x04
```

### 7. 1. Manipulate Plaintext (command 3)

Since this script adds the unknown FLAG text to our plaintext as follow. If we input 31-bytes string ('1' \* 31), the string will be padded and separated into each block with 16-bytes size. As a result, the middle block will be '111111111111111F'. At this point, try to input the string ('1' \* 31 + 'F') as plaintext. What will be the each block? As above, the middle block ('111111111111111F') will be the same as the previous one. It means that our first input ('1' \* 31) and the second input ('1

```python
# 1. Our plaintext ('1'*31 + 'F') + '<REDACTED_FLAG>'
111111111111111111111111111111FFLAG{unknown}

# 2. Separate it.
1111111111111111 111111111111111F <REDACTED_FLAG>\x03\x03\x03
```

### 8. 2. Brute Force

Using the above mechanism, we can find the FLAG by bruteforcing characters while decreasing the number of '1' ('1'\*31, '1'\*30, '1'\*29, …). Comparing the first input ('1' \* N) and the second input ('1' \* N + 'some characters'), we will be able to find the FLAG. Below is the Python script for doing that. Run the script and the output will be as below. We could find the FLAG by bruteforcing plaintext without knowing the key.

```python
def bruteforce():
	flag = ''
  total = 32 - 1
  chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_-~!?#%&@{}'

  while True:
		payload = '1' * (total - len(flag))
    ciphertext_1 = encrypt(payload.encode())

    for c in chars:
		  ciphertext_2 = encrypt((payload + flag + c).encode())
			# Comapare the middle blocks ([32:64]) of each encrypted text
	    if ciphertext_2[32:64] == ciphertext_1[32:64]:
		    flag += c
        print(flag)
        break

bruteforce()
```

**Expected:** output will be as below.

### 9. 2. Brute Force (command 2)

Using the above mechanism, we can find the FLAG by bruteforcing characters while decreasing the number of '1' ('1'\*31, '1'\*30, '1'\*29, …). Comparing the first input ('1' \* N) and the second input ('1' \* N + 'some characters'), we will be able to find the FLAG. Below is the Python script for doing that. Run the script and the output will be as below. We could find the FLAG by bruteforcing plaintext without knowing the key.

```python
F
FL
FLA
FLAG
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
<REDACTED_FLAG>
```

**Expected:** output will be as below.

## Placeholders to review

`ENC`, `HEX`, `REDACTED_FLAG`, `MODE_ECB`, `FLA`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
