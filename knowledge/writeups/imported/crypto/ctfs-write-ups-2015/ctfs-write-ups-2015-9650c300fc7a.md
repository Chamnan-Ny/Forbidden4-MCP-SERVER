# Cyber Security Challenge 2015: One Way

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-84D5D2DD3AE3B87F`
> Repository: ctfs/write-ups-2015
> Original path: cyber-security-challenge-2015/cryptography/one-way/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/cryptography/one-way/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** Cyber Security Challenge 2015
**Difficulty:** 

## Description

Category: Cryptography Points: 100 Description: We want our employees to be able to send us confidential information which only we can decrypt. Since we don’t believe in PKI (for religious reasons), we made our own crypto system. (Homemade is always better!). We prevent tampering, we took some precautions: A salt is added to each request and the IV is chosen at random for every connection. Take a look at the given clientFramework.py file for more info on how to use our crypto system.

## Concept

Category: Cryptography Points: 100 Description: We want our employees to be able to send us confidential information which only we can decrypt. Since we don’t believe in PKI (for religious reasons), we made our own crypto system. (Homemade is always better!). We prevent tampering, we took some precautions: A salt is added to each request and the IV is chosen at random for every connection. Take a look at the given clientFramework.py file for more info on how to use our crypto system.

## Objective

Reproduce the documented solution for Cyber Security Challenge 2015: One Way and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)
- Write-up (command 3)

## Tools

python, strings, file

## Phases

### analysis: Write-up

_By Ruben Tytgat on ._ Yesterday I participated in the Cyber Security Challenge with my friends Kwinten, Tom and Youri (as team Infogroep). One of the challenges I helped break was the 'One Way' crypto challenge. This was a fun challenge, so I wanted to share our solution. The challenge consists of a server which encrypts your input using AES in CBC mode with an unknown key. The objective is to retrieve the salt this server appends to your input before it encrypts it. The server's code is mostly

```python
def updateIV(currentIV):
	nextIV = ""
	for i in range(0, len(currentIV)):
		k = ord(currentIV[i])
		k += 42
		k %= 0xFF
		nextIV += chr(k)
	return nextIV

def encrypt(plaintext):

	# Send the data
	send_blob(s, plaintext)

	# Receive the data (yawn)
	data = recv_blob(s)

	# The IV is the first 16 bytes of the data
	iv = data[:16]

	# And the encrypted string is the rest. 
	encrypted = data[16:]

	# We don't care about the other blocks.
	return iv, encrypted[:16]

def xor_string(msg, iv):
	res = ""
	for i in range(0, len(msg)):
		k = ord(msg[i]) ^ ord(iv[i])
		res += chr(k)
	return res

def encrypt_directly(prevIV, msg):
	# Calculate the next IV.
	nextIV = updateIV(prevIV)

	# Do an XOR of the message with the IV. The server will XOR again, yielding
	# the original message.
	xored = xor_string(msg, nextIV)

	# Encrypt and return new IV and encrypted data.
	return encrypt(xored)
```

### analysis: Write-up (command 2)

_By Ruben Tytgat on ._ Yesterday I participated in the Cyber Security Challenge with my friends Kwinten, Tom and Youri (as team Infogroep). One of the challenges I helped break was the 'One Way' crypto challenge. This was a fun challenge, so I wanted to share our solution. The challenge consists of a server which encrypts your input using AES in CBC mode with an unknown key. The objective is to retrieve the salt this server appends to your input before it encrypts it. The server's code is mostly

```python
def find_iv_after_iterations(iv, amount):
	for i in range(amount):
		iv = updateIV(iv)
	return iv
```

### analysis: Write-up (command 3)

_By Ruben Tytgat on ._ Yesterday I participated in the Cyber Security Challenge with my friends Kwinten, Tom and Youri (as team Infogroep). One of the challenges I helped break was the 'One Way' crypto challenge. This was a fun challenge, so I wanted to share our solution. The challenge consists of a server which encrypts your input using AES in CBC mode with an unknown key. The objective is to retrieve the salt this server appends to your input before it encrypts it. The server's code is mostly

```python
# IV is randomized when first connecting, so we need to get the initial random IV.
# Just encrypt something random to get the IV.
iv, ignore = encrypt("    ")
decoded_flag = ""

# For every character of the flag
for flag_length in range(8):
	# Initialize a rainbow table
	rainbow = {}

	# Create a padding string leaving space for the characters we already figured out
	# and for the one we are going to be guessing now.
	padding = 'a' * (16 - flag_length - 1)

	# We're going to be doing 256 requests to build our rainbow table
	# The request where we actually send a character less and pull one character
	# out of the salt will be the 257'th, so calculate the IV for that iteration.
	next_query_iv = find_iv_after_iterations(iv, 257)

	# For every possible value of the next character
	# Note: you really only need to iterate on the characters that are potentially
	# in the flag here. We're just checking every ASCII code for simplicity's sake.
	for j in range(256):
		# Send a guess to obtain the hash for that guess.
		# XOR the input with the IV to be used when checking in our table.
		# The padding gets XOR'ed as well, but we don't care, it's just padding.
		rainbow_preparation = xor_string(padding + decoded_flag + chr(j), next_query_iv)

		# Send the prepared string directly into the AES encryptor.
		# Store the IV for the next iteration.
		iv, encrypted = encrypt_directly(iv, rainbow_preparation)

		# Store in our rainbow table.
		rainbow[encrypted] = chr(j)

	# By now we should have next_query_iv as the next iv.
	# We send only padding, and let the server add a part of the salt.
	# We don't use encrypt_directly here, because we also XOR'ed the padding
	# when building the rainbow table.
	iv, encrypted = encrypt(padding)
	decoded_flag = decoded_flag + rainbow[encrypted]

# Full calculated flag
print "Decoded flag: ", decoded_flag
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `cyber-security-challenge-2015/cryptography/one-way/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/cyber-security-challenge-2015/cryptography/one-way/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
