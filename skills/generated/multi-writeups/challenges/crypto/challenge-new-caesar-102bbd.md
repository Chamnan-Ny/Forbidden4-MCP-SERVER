---
id: challenge-new-caesar-102bbd
name: New caesar
description: A monoalphabetic substition cipher with a right shift of 3. Now that the fancing words are out of the way, what does it actually do? Well the classic caesar cipher just takes each letter and shifts it 3 positions to the right in the alphabet. If the shift would go over the length of the alphabet, then just loop back around. We have been given cipher text and the source code used to encrypt it.
category: crypto
triggers: [new caesar, classical_ciphers, unknown, new, caesar]
tools: [python]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: xnomas-picoctf-2021-writeups-7dbf7d7f9c30
source_type: challenge
version: 1.0.0
level: technique
depends_on: [crypto-category-overview]
references: [skill:crypto-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# New caesar

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-picoctf-2021-writeups-7dbf7d7f9c30.json` (`TECH-3C85485E685C5711`)
**Source validation:** `imported`

## When to use

- New caesar
- classical_ciphers
- Unknown

## Steps

### 1. new_caesar.py

Lets look at the variables first:

```python
import string

LOWERCASE_OFFSET = ord("a") 

ALPHABET = string.ascii_lowercase[:16]
```

### 2. new_caesar.py (command 2)

Lets look at the variables first:

```python
def b16_encode(plain):
	enc = ""
	for c in plain:
		binary = "{0:08b}".format(ord(c))
		enc += ALPHABET[int(binary[:4], 2)]
		enc += ALPHABET[int(binary[4:], 2)]
	return enc
```

### 3. new_caesar.py (command 3)

Lets look at the variables first:

```python
python
>>> f'{ord("a"):08b}'
'01100001'
>>> int(f'{ord("a"):08b}',2)
97
```

### 4. solve.py

Now we just have to reverse it all:

```python
def shift(c, k):
	t1 = ord(c) + offset
	t2 = ord(k) + offset
	return alphabet[(t1 + t2) % len(alphabet)]
```

### 5. solve.py (command 2)

Now we just have to reverse it all:

```python
def b16_decode(encoded):
	
	for e in encoded:
		p1 = f"{alphabet.index(encoded[:1]):04b}"
		p2 = f"{alphabet.index(encoded[1:]):04b}"

		binary = p1 + p2
		char = chr(int(binary,2))
		
		return char
```

### 6. solve.py (command 3)

Now we just have to reverse it all:

```python
def check(text):
	for t in text:
		if t not in string.printable:
			return False

	return True
```

## Placeholders to review

`LOWERCASE_OFFSET`, `ALPHABET`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
