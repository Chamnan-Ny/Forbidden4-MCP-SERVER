---
id: challenge-xor-bitwise-operations-9ae1c2
name: xor bitwise operations
description: For XORing, we can use ^ operator. Here is Python script example to XOR. Also use the XOR key for xoring a target value. The above operation does the following calculation internally. 1. Convert the decimal 21 of the target to the binary (10101). 2. Convert the decimal 2 of the key to the binary (00010). 3. XOR the bits at each position as below. By the way, each value can be replaced individually as follows. In CTF, we may be able to use this principle to calculate the xor key.
category: pwn
triggers: [xor bitwise operations, general, unknown, xor, bitwise, operations]
tools: [python, pwntools, strings, pycryptodome]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-exploit-notes-7c49fd3dac6a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [pwn-category-overview]
references: [skill:pwn-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# xor bitwise operations

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-exploit-notes-7c49fd3dac6a.json` (`TECH-7241321B21298A15`)
**Source validation:** `imported`

## When to use

- xor bitwise operations
- general
- Unknown

## Steps

### 1. Basic

For XORing, we can use ^ operator. Here is Python script example to XOR. Also use the XOR key for xoring a target value. The above operation does the following calculation internally. 1. Convert the decimal 21 of the target to the binary (10101). 2. Convert the decimal 2 of the key to the binary (00010). 3. XOR the bits at each position as below. By the way, each value can be replaced individually as follows. In CTF, we may be able to use this principle to calculate the xor key.

```python
target = 21
xor_key = 2

print(target ^ xor_key)
# 23
```

**Expected:** a ^ b = c a ^ c = b b ^ c = a

### 2. Basic (command 2)

For XORing, we can use ^ operator. Here is Python script example to XOR. Also use the XOR key for xoring a target value. The above operation does the following calculation internally. 1. Convert the decimal 21 of the target to the binary (10101). 2. Convert the decimal 2 of the key to the binary (00010). 3. XOR the bits at each position as below. By the way, each value can be replaced individually as follows. In CTF, we may be able to use this principle to calculate the xor key.

```python
10101 # binary for 21
# XOR
00010 # binary for 2

# Result
10111 # binary for 23
```

**Expected:** a ^ b = c a ^ c = b b ^ c = a

### 3. XOR Characters

We can also XOR each character. The above operation does the following calculation internally. 1. Convert the character ‘a’ to the Unicode 97. It’s 1100001 in binary. 2. Convert the character ‘b’ to the Unicode 98. It’s 1100010 in binary. 3. XOR the bits at each position as below.

```python
ord('a') ^ ord('b')
# 3
```

### 4. XOR Characters (command 2)

We can also XOR each character. The above operation does the following calculation internally. 1. Convert the character ‘a’ to the Unicode 97. It’s 1100001 in binary. 2. Convert the character ‘b’ to the Unicode 98. It’s 1100010 in binary. 3. XOR the bits at each position as below.

```python
1100001 # binary for 'a'
# XOR
1100010 # binary for 'b'

# Result
0000011 # binary for 3
```

### 5. XOR Strings

In addition, we can also XOR strings by XORing the bits at each position. The above operation does the following calculation. 1. Convert the ciphertext to the binary. 2. Convert the XOR key to the binary. 3. Loop each byte and XOR each one. 4. Convert the result bytes to Hex. Using strxor of PyCryptodome We can also use strxor method of pycryptodome module in Python. from Crypto.Util.strxor import strxor print(strxor(b"hello", b"world")) b'\x1f\n\x1e\x00\x0b'

```python
ciphertext = "5d41402abc4b2a76b9719d911017c592"
key = "secret"

# Convert each string to bytes
ciphertext_bytes = bytes.fromhex(ciphertext)
key_bytes = key.encode()

# XOR operation
xored_bytes = bytes(a ^ b for a, b in zip(ciphertext_bytes, key_bytes))

# Convert the result to Hex
xored_hex = xored_bytes.hex()

print("Result:", xored_hex)
```

### 6. XOR with Pwntools

We can easily XOR using the xor module of pwntools. First off, install pwntools if you don't have. To decrypt the encrypted text with XOR, write Python script such as below.

```python
pip install pwntools
```

### 7. XOR with Pwntools (command 2)

We can easily XOR using the xor module of pwntools. First off, install pwntools if you don't have. To decrypt the encrypted text with XOR, write Python script such as below.

```python
from pwn import xor

ciphertext = "5d41402abc4b2a76b9719d911017c592"
key = "secret"

xored = xor(bytes.fromhex(ciphertext), key.encode())
```

### 8. Brute Force XOR Key with 0/Null

If we specify 0 or \x00 to the target value, the result is the key as it is. Using the principle, we may be able to get the XOR key by brute forcing. The output of the above script will be the following:

```python
0 ^ 1 # result: 1
0 ^ 2 # result: 2
...
0 ^ 999 # result: 999
```

**Expected:** s se sec secr secre secret secret secret secret secret

### 9. Brute Force XOR Key with 0/Null (command 2)

If we specify 0 or \x00 to the target value, the result is the key as it is. Using the principle, we may be able to get the XOR key by brute forcing. The output of the above script will be the following:

```python
xor_key = b'secret'

null_payload = b''
for i in range(10):
    null_payload += b'\x00'
    result = bytes([a ^ b for a, b in zip(null_payload, xor_key)])
    print(result.decode())
```

**Expected:** s se sec secr secre secret secret secret secret secret

### 10. Brute Force XOR Key leveraging Partial Strings

This is a common CTF problem. If we have already a partial string of the flag such as <REDACTED_FLAG>

```python
# All (almost) characters that are used for brute forcing
chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!\"#$%&\'()~=~|`{}+*}<>?_@[]:;,./"

def calc_key(ciphertext: str) -> str:
	# Convert string to bytes
	ciphertext_bytes = ciphertext.encode()

	# The final flag will be "<REDACTED_FLAG>"
	flag_part = "<REDACTED_FLAG>"
	
	# Determine the first 5 characters of the key
	key_part = ''.join(chr(ciphertext_bytes[i] ^ ord(flag_part[i])) for i in range(0, len(flag_part)))
	print(f"key_part: {key_part}")

	# Find last key character by brute forcing characters and XORing
	for c in chars:
	    key = key_part + c
	    # XORing with key
	    flag = ''.join(chr(b ^ ord(key[i % len(key)])) for i, b in enumerate(ciphertext_bytes))
	    if flag.startswith("<REDACTED_FLAG>"):
	        print(f"flag: {flag}")
	        print(f"key: {key}")
	        return key

		# Not found...
    return ''
```

## Placeholders to review

`REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
