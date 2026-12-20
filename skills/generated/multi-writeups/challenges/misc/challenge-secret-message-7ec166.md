---
id: challenge-secret-message-7ec166
name: Secret Message
description: In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:
category: misc
triggers: [secret message, encoding, unknown, secret, message]
tools: [python]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: xnomas-neton-writeups-2021-7924c13b397a
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Secret Message

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `xnomas-neton-writeups-2021-7924c13b397a.json` (`TECH-3D0CD974F656918B`)
**Source validation:** `imported`

## When to use

- Secret Message
- encoding
- Unknown

## Steps

### 1. Encoder

In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:

```python
def encrypt(pwd, s):
	n = 0
	for c in pwd: n += ord(c)
	lc = string.ascii_lowercase  
	uc = string.ascii_uppercase	
	tcyph = str.translate(s, str.maketrans(lc + uc, lc[13:] + lc[:13] + uc[13:] + uc[:13]))
	fcyph = ''
	for c in tcyph: fcyph += chr(ord(c) + n)
	return fcyph
```

### 2. Encoder (command 2)

In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:

```python
def encrypt(pwd, s):
	n = 0
	for c in pwd: 
		n += ord(c) # get ascii value of c, add to n

	"""
	lc + uc = all letters upper and lower
	"""
	lc = string.ascii_lowercase  
	uc = string.ascii_uppercase
	
	"""
	>>> lc[13:]+lc[:13]
'		nopqrstuvwxyzabcdefghijklm
	>>> uc[13:]+uc[:13]
		NOPQRSTUVWXYZABCDEFGHIJKLM
	"""

	tcyph = str.translate(s, str.maketrans(lc + uc, lc[13:] + lc[:13] + uc[13:] + uc[:13]))
	fcyph = ''
	
	for c in tcyph: 
		fcyph += chr(ord(c) + n)
	
	"""
	fcyph is 68 characters
	"""

	return fcyph
```

### 3. Encoder (command 3)

In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:

```python
lc[13:]+lc[:13] == 'nopqrstuvwxyzabcdefghijklm'
uc[13:]+uc[:13] == 'NOPQRSTUVWXYZABCDEFGHIJKLM'
```

### 4. Finding the offset

From encode.py we know that the encoding is not just a translation, but an offset n is added to the ascii values of each character of the final message. n is the sum of ascii values of some password pwd. Since we don't have that, there is an option to bruteforce:

```python
import string

lc = string.ascii_lowercase  
uc = string.ascii_uppercase

tcyph = str.translate('NETON', str.maketrans(lc + uc, lc[13:] + lc[:13] + uc[13:] + uc[:13]))
fcyph = ''

neton = '̜͍͑͋˻͒̽͊˼˻͇̽̓˻͍͉̼͍̀͌˻͑͂̇˻͉͓͍͂˻͇̽̓̀˻͉͉̀͌̕ͅ˻̢̜̭̝̜͖̼̺͍̺͕͇̺͎̼̌͋̎͋̋͌̀̌̎͌͘'

for n in range(200,1000):
	for c in neton:
		fcyph = fcyph + chr(ord(c) - n)
	print(f'n: {n} result: {fcyph}')
	fcyph = ''
```

### 5. Finding the offset (command 2)

From encode.py we know that the encoding is not just a translation, but an offset n is added to the ascii values of each character of the final message. n is the sum of ascii values of some password pwd. Since we don't have that, there is an option to bruteforce: Documented artifact: n: 731 result: Avpr wbo! lbh rnearq vg, gnxr lbhe njneq: <REDACTED_FLAG>

### 6. Finding the offset (command 3)

From encode.py we know that the encoding is not just a translation, but an offset n is added to the ascii values of each character of the final message. n is the sum of ascii values of some password pwd. Since we don't have that, there is an option to bruteforce:

```python
import string

message = 'Avpr wbo! lbh rnearq vg, gnxr lbhe njneq: <REDACTED_FLAG>'

lc = string.ascii_lowercase  
uc = string.ascii_uppercase

tcyph = str.translate(message, str.maketrans(lc[13:] + lc[:13] + uc[13:] + uc[:13],lc + uc))
print(tcyph)
```

## Placeholders to review

`NOPQRSTUVWXYZABCDEFGHIJKLM`, `NETON`, `REDACTED_FLAG`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
