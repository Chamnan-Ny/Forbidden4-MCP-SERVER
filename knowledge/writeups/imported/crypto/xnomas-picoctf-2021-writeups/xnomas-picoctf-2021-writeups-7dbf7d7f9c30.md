# New caesar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3C85485E685C5711`
> Repository: xnomas/PicoCTF-2021-Writeups
> Original path: New_caesar/README.md
> Source: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/New_caesar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** Unknown
**Difficulty:** 

## Description

A monoalphabetic substition cipher with a right shift of 3. Now that the fancing words are out of the way, what does it actually do? Well the classic caesar cipher just takes each letter and shifts it 3 positions to the right in the alphabet. If the shift would go over the length of the alphabet, then just loop back around. We have been given cipher text and the source code used to encrypt it.

## Concept

A monoalphabetic substition cipher with a right shift of 3. Now that the fancing words are out of the way, what does it actually do? Well the classic caesar cipher just takes each letter and shifts it 3 positions to the right in the alphabet. If the shift would go over the length of the alphabet, then just loop back around. We have been given cipher text and the source code used to encrypt it.

## Objective

Reproduce the documented solution for New caesar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- new_caesar.py
- new_caesar.py (command 2)
- new_caesar.py (command 3)
- solve.py

## Tools

python

## Phases

### analysis: new_caesar.py

Lets look at the variables first:

```py
import string

LOWERCASE_OFFSET = ord("a") 

ALPHABET = string.ascii_lowercase[:16]
```

### analysis: new_caesar.py (command 2)

Lets look at the variables first:

```py
def b16_encode(plain):
	enc = ""
	for c in plain:
		binary = "{0:08b}".format(ord(c))
		enc += ALPHABET[int(binary[:4], 2)]
		enc += ALPHABET[int(binary[4:], 2)]
	return enc
```

### analysis: new_caesar.py (command 3)

Lets look at the variables first:

```py
python
>>> f'{ord("a"):08b}'
'01100001'
>>> int(f'{ord("a"):08b}',2)
97
```

### exploitation: solve.py

Now we just have to reverse it all:

```py
def shift(c, k):
	t1 = ord(c) + offset
	t2 = ord(k) + offset
	return alphabet[(t1 + t2) % len(alphabet)]
```

### exploitation: solve.py (command 2)

Now we just have to reverse it all:

```py
def b16_decode(encoded):
	
	for e in encoded:
		p1 = f"{alphabet.index(encoded[:1]):04b}"
		p2 = f"{alphabet.index(encoded[1:]):04b}"

		binary = p1 + p2
		char = chr(int(binary,2))
		
		return char
```

### exploitation: solve.py (command 3)

Now we just have to reverse it all:

```py
def check(text):
	for t in text:
		if t not in string.printable:
			return False

	return True
```

## Source

- Repository: `xnomas/PicoCTF-2021-Writeups`
- Path: `New_caesar/README.md`
- Commit: `efe24043674b05bc524142d193a3d70ab2c4f148`
- URL: https://github.com/xnomas/PicoCTF-2021-Writeups/blob/efe24043674b05bc524142d193a3d70ab2c4f148/New_caesar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
