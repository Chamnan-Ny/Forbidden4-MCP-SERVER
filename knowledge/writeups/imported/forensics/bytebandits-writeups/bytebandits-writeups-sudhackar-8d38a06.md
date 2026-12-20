# sudhackar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A4DECFA4C7A3D21A`
> Repository: ByteBandits/writeups
> Original path: csaw-quals-2015/forensics/transfer/sudhackar/README.md
> Source: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-quals-2015/forensics/transfer/sudhackar/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** CSAW Quals 2015
**Difficulty:** 

## Description

Public csaw quals 2015 write-up for sudhackar.

## Concept

Reproduce the documented solution for sudhackar and recover the flag.

## Objective

Reproduce the documented solution for sudhackar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 0/2 snippets parsed; none executed.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python, file, wireshark

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import string
import random
from base64 import b64encode, b64decode

FLAG = ''

enc_ciphers = ['rot13', 'b64e', 'caesar']
# dec_ciphers = ['rot13', 'b64d', 'caesard']

def rot13(s):
	_rot13 = string.maketrans("ABCDEFGHIJKLMabcdefghijklmNOPQRSTUVWXYZnopqrstuvwxyz","NOPQRSTUVWXYZnopqrstuvwxyzABCDEFGHIJKLMabcdefghijklm")
	return string.translate(s, _rot13)

def b64e(s):
	return b64encode(s)

def caesar(plaintext, shift=3):
    alphabet = string.ascii_lowercase
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    table = string.maketrans(alphabet, shifted_alphabet)
    return plaintext.translate(table)

def encode(pt, cnt=5):
	tmp = '2{}'.format(b64encode(pt))
	for cnt in xrange(cnt):
		c = random.choice(enc_ciphers)
		i = enc_ciphers.index(c) + 1
		_tmp = globals()[c](tmp)
		tmp = '{}{}'.format(i, _tmp)
		print tmp,c,i

	return tmp

if __name__ == '__main__':
	print encode(FLAG)
#2Mk16Sk5iakYxVFZoS1RsWnZXbFZaYjFaa1prWmFkMDVWVGs1U2IyODFXa1ZuTUZadU1YVldiVkphVFVaS1dGWXlkbUZXTVdkMVprWnJWMlZHYz...
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
import string
import random
from base64 import b64encode, b64decode
def rot13(s):
	_rot13 = string.maketrans("NOPQRSTUVWXYZnopqrstuvwxyzABCDEFGHIJKLMabcdefghijklm","ABCDEFGHIJKLMabcdefghijklmNOPQRSTUVWXYZnopqrstuvwxyz")
	return string.translate(s, _rot13)

def b64e(s):
	return b64decode(s)

def caesar(plaintext, shift=-3):
	alphabet = string.ascii_lowercase
	shifted_alphabet = alphabet[shift:] + alphabet[:shift]
	table = string.maketrans(alphabet, shifted_alphabet)
	return plaintext.translate(table)

a='''2Mk16Sk5iakYxVFZoS1RsWnZXbFZaYjFaa1prWmFkMDVWVGs1U2IyODFXa1ZuTUZa...'''

def decrypt(s):
	if int(s[0])==1:
		return rot13(s[1:])
	if int(s[0])==2:
		return b64e(s[1:])
	if int(s[0])==3:
		return caesar(s[1:])

for i in range(80):
	try:
		a=decrypt(a)
	except:
		pass
print a
```

## Source

- Repository: `ByteBandits/writeups`
- Path: `csaw-quals-2015/forensics/transfer/sudhackar/README.md`
- Commit: `dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778`
- URL: https://github.com/ByteBandits/writeups/blob/dbf943fea5da5ec3b2d7d6048b8ab1bdb2be8778/csaw-quals-2015/forensics/transfer/sudhackar/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
