# Encrypt and MAC - Authentication through Encrypt-and-MAC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0EBF8D270443B72E`
> Repository: ashutosh1206/Crypton
> Original path: Authenticated-Encryption/AE-with-MACs/Encrypt-and-MAC/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/Encrypt-and-MAC/README.md#communication-through-encrypt-and-mac
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Consider Alice as the sender and Bob as the receiver. To send a message, Alice can do the following: 1. Encrypt the message using an Authenticated Encryption algorithm with Encrypt-and-MAC and transmit both the ciphertext and the authentication tag: The string that is to sent should contain IV (if the ciphertext / authentication tag is generated using CBC mode), a ciphertext and an authentication tag.

## Concept

Consider Alice as the sender and Bob as the receiver. To send a message, Alice can do the following: 1. Encrypt the message using an Authenticated Encryption algorithm with Encrypt-and-MAC and transmit both the ciphertext and the authentication tag: The string that is to sent should contain IV (if the ciphertext / authentication tag is generated using CBC mode), a ciphertext and an authentication tag.

## Objective

Apply the documented Authentication through Encrypt-and-MAC technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Consider Alice as the sender and Bob as the receiver. To send a message, Alice can do the following: 1. Encrypt the message using an Authenticated Encryption algorithm with Encrypt
- Communication through Encrypt-and-MAC
- After receiving the ciphertext and the authentication tag Bob does the following: 1. Decrypt the ciphertext to get the plaintext 2. Calculate the authentication tag of the plaintex
- Authentication through Encrypt-and-MAC

## Tools

python

## Phases

### analysis: Recognize Authentication through Encrypt-and-MAC

After receiving the ciphertext and the authentication tag Bob does the following: 1. Decrypt the ciphertext to get the plaintext 2. Calculate the authentication tag of the plaintext received and check if it matches with the tag received from Alice. If yes, then the message is valid, otherwise it isn't

### exploitation: Authentication through Encrypt-and-MAC

Apply the documented authentication through encrypt-and-mac technique with challenge-specific parameters and inspect the result.

```python
def decrypt(ciphertext, iv, key, blocksize):
	ciphertext = ciphertext.decode("hex")
	obj1 = AES.new(key, AES.MODE_CBC, iv)
	plaintext = obj1.decrypt(ciphertext)
	return unpad(plaintext)
	
def cbc_mac_auth(input_str, iv, mac_key, blocksize, auth_tag):
	input_str = pad(input_str, blocksize)
	obj1 = AES.new(mac_key, AES.MODE_CBC, iv)
	chk_tag = obj1.encrypt(input_str)[-blocksize:].encode("hex")
	if chk_tag == auth_tag:
		print "Verification Successful"
		return 1
	else:
		print "Verification Failed"
		return 0

def decrypt_and_auth(cookie, key, blocksize, mac_key):
	iv, ciphertext, auth_tag = cookie.split(":")
	iv = iv.decode("hex")
	input_str = decrypt(ciphertext, iv, key, blocksize) 
	if cbc_mac_auth(input_str, iv, mac_key, blocksize, auth_tag):
		return "Plaintext: ", input_str
	else:
		return "Verification failed, so nothing for you!"
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Authenticated-Encryption/AE-with-MACs/Encrypt-and-MAC/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/Encrypt-and-MAC/README.md#communication-through-encrypt-and-mac
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/Encrypt-and-MAC/README.md
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/Encrypt-and-MAC/README.md#authentication-through-encrypt-and-mac

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
