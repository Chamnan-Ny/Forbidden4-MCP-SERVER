# Secret Message

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3D0CD974F656918B`
> Repository: xnomas/NetOn-Writeups-2021
> Original path: SecretMessage/README.md
> Source: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/SecretMessage/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:

## Concept

In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:

## Objective

Reproduce the documented solution for Secret Message and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Encoder
- Encoder (command 2)
- Encoder (command 3)
- Finding the offset

## Tools

python

## Phases

### analysis: Encoder

In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:

```py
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

### analysis: Encoder (command 2)

In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:

```py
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

### analysis: Encoder (command 3)

In this challenge we have some source code enc.py and the flag in an encoded format in flag.txt:

```python
lc[13:]+lc[:13] == 'nopqrstuvwxyzabcdefghijklm'
uc[13:]+uc[:13] == 'NOPQRSTUVWXYZABCDEFGHIJKLM'
```

### analysis: Finding the offset

From encode.py we know that the encoding is not just a translation, but an offset n is added to the ascii values of each character of the final message. n is the sum of ascii values of some password pwd. Since we don't have that, there is an option to bruteforce:

```py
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

### analysis: Finding the offset (command 2)

From encode.py we know that the encoding is not just a translation, but an offset n is added to the ascii values of each character of the final message. n is the sum of ascii values of some password pwd. Since we don't have that, there is an option to bruteforce:

Documented artifact:
n: 731 result: Avpr wbo! lbh rnearq vg, gnxr lbhe njneq: <REDACTED_FLAG>

### analysis: Finding the offset (command 3)

From encode.py we know that the encoding is not just a translation, but an offset n is added to the ascii values of each character of the final message. n is the sum of ascii values of some password pwd. Since we don't have that, there is an option to bruteforce:

```py
import string

message = 'Avpr wbo! lbh rnearq vg, gnxr lbhe njneq: <REDACTED_FLAG>'

lc = string.ascii_lowercase  
uc = string.ascii_uppercase

tcyph = str.translate(message, str.maketrans(lc[13:] + lc[:13] + uc[13:] + uc[:13],lc + uc))
print(tcyph)
```

## Source

- Repository: `xnomas/NetOn-Writeups-2021`
- Path: `SecretMessage/README.md`
- Commit: `705698f7cd29dcca0bf8d37e8904754aac31d461`
- URL: https://github.com/xnomas/NetOn-Writeups-2021/blob/705698f7cd29dcca0bf8d37e8904754aac31d461/SecretMessage/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
