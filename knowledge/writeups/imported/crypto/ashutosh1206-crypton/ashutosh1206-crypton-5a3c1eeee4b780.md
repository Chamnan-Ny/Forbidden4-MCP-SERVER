# Encrypt-then-MAC - Authentication using Encrypt-then-MAC

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CB0AC45A44FDD0B1`
> Repository: ashutosh1206/Crypton
> Original path: Authenticated-Encryption/AE-with-MACs/Encrypt-then-MAC/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/Encrypt-then-MAC/README.md#authentication-using-encrypt-then-mac
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

After receiving Alice's message: 1. Bob splits the string received into two, first part is the ciphertext C and second part is the authentication tag T. 2. Authentication Step: Bob checks if MAC of the ciphertext received is equal to the authentication tag received: If they match, then the process moves onto the next step, otherwise Bob would send a VerificationError to Bob and will not move further. 3. After the ciphertext is authenticated, Bob decrypts the message M as: , where D() is the decryption function 4. Bob sends an acknowledgement to Alice that the message has been received and read

## Concept

After receiving Alice's message: 1. Bob splits the string received into two, first part is the ciphertext C and second part is the authentication tag T. 2. Authentication Step: Bob checks if MAC of the ciphertext received is equal to the authentication tag received: If they match, then the process moves onto the next step, otherwise Bob would send a VerificationError to Bob and will not move further. 3. After the ciphertext is authenticated, Bob decrypts the message M as: , where D() is the decryption function 4. Bob sends an acknowledgement to Alice that the message has been received and read

## Objective

Apply the documented Authentication using Encrypt-then-MAC technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- After receiving Alice's message: 1. Bob splits the string received into two, first part is the ciphertext C and second part is the authentication tag T. 2. Authentication Step: Bob
- Authentication using Encrypt-then-MAC

## Tools

python

## Phases

### analysis: Recognize Authentication using Encrypt-then-MAC

After receiving Alice's message: 1. Bob splits the string received into two, first part is the ciphertext C and second part is the authentication tag T. 2. Authentication Step: Bob checks if MAC of the ciphertext received is equal to the authentication tag received: If they match, then the process moves onto the next step, otherwise Bob would send a VerificationError to Bob and will not move further. 3. After the ciphertext is authenticated, Bob decrypts the message M as: , where D() is the decryption function 4. Bob sends an acknowledgement to Alice that the message has been received and read

### exploitation: Authentication using Encrypt-then-MAC

Apply the documented authentication using encrypt-then-mac technique with challenge-specific parameters and inspect the result.

```python
def decrypt(ciphertext, iv, key, blocksize):
	obj1 = AES.new(key, AES.MODE_CBC, iv)
	plaintext = obj1.decrypt(ciphertext)
	return unpad(plaintext)

def auth_check(session_cookie, iv, key, mac_key, blocksize):
	ciphertext, tag = session_cookie.split(":")
	ciphertext = ciphertext.decode("hex")
	tag = tag.decode("hex")
	if cbc_mac_gen(ciphertext, iv, mac_key, blocksize) == tag:
		print "Authentication Successful"
		return decrypt(ciphertext, iv, key, blocksize)
	else:
		print "Authentication Failed"
		return 0
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Authenticated-Encryption/AE-with-MACs/Encrypt-then-MAC/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/Encrypt-then-MAC/README.md#authentication-using-encrypt-then-mac
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/Encrypt-then-MAC/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
