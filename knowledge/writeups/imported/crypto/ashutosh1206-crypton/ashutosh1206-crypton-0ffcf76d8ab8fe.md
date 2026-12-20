# MAC-then-Encrypt - Authentication through MAC-then-Encrypt

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-108018B36627C135`
> Repository: ashutosh1206/Crypton
> Original path: Authenticated-Encryption/AE-with-MACs/MAC-then-Encrypt/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/MAC-then-Encrypt/README.md#sending-messages-securely-using-mac-then-encrypt
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Consider Alice as the sender and Bob as the receiver. Bob will not only decrypt the message and read it, but also check if the authenticated tag of the message received is equal to the authentication tag received. The message is accepted by Bob only if this condition holds true. To send a message through MAC-then-Encrypt technique: 1. Assuming the message to be sent is M, Alice computes it's corresponding authenticated tag T as: , where k2 is the key used to generate the authentication tag. Note that key is not known to the attacker. Also, the mechanism of this technique is not affected by the type of the algorithm used to generate the authentication tag. Alice can used either a Hash based M

## Concept

Consider Alice as the sender and Bob as the receiver. Bob will not only decrypt the message and read it, but also check if the authenticated tag of the message received is equal to the authentication tag received. The message is accepted by Bob only if this condition holds true. To send a message through MAC-then-Encrypt technique: 1. Assuming the message to be sent is M, Alice computes it's corresponding authenticated tag T as: , where k2 is the key used to generate the authentication tag. Note that key is not known to the attacker. Also, the mechanism of this technique is not affected by the type of the algorithm used to generate the authentication tag. Alice can used either a Hash based M

## Objective

Apply the documented Sending messages securely using MAC-then-Encrypt technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Consider Alice as the sender and Bob as the receiver. Bob will not only decrypt the message and read it, but also check if the authenticated tag of the message received is equal to
- Sending messages securely using MAC-then-Encrypt
- After receiving Alice's message, Bob does the following: 1. Decrypts the ciphertext C using key k1: 2. Bob now has the decrypted ciphertext. As we know that the plaintext obtained
- Authentication through MAC-then-Encrypt

## Tools

python

## Phases

### analysis: Recognize Authentication through MAC-then-Encrypt

After receiving Alice's message, Bob does the following: 1. Decrypts the ciphertext C using key k1: 2. Bob now has the decrypted ciphertext. As we know that the plaintext obtained is a concatenation of message M and authentication T. Bob now separates M and T and also checks if MAC of the message obtained is equal to the authentication tag T: If the tags match, then M will be accepted and an acknowledge will be sent to Alice. Otherwise, a VerificationError will be generated.

### exploitation: Authentication through MAC-then-Encrypt

Apply the documented authentication through mac-then-encrypt technique with challenge-specific parameters and inspect the result.

```python
def decrypt(ciphertext, iv, key, blocksize):
	obj1 = AES.new(key, AES.MODE_CBC, iv)
	plaintext = obj1.decrypt(ciphertext)
	return unpad(plaintext)

def cbc_mac_auth(input_str, iv, mac_key, blocksize, auth_tag):
	input_str = pad(input_str, blocksize)
	obj1 = AES.new(mac_key, AES.MODE_CBC, iv)
	chk_tag = obj1.encrypt(input_str)[-blocksize:]
	if chk_tag == auth_tag:
		print "Verification Successful"
		return 1
	else:
		print "Verification Failed"
		return 0

def auth_check(cookie, iv, key, mac_key, blocksize):
	iv, ciphertext = cookie.split(":")
	iv = iv.decode("hex")
	ciphertext = ciphertext.decode("hex")
	plaintext = decrypt(ciphertext, iv, key, blocksize)
	input_str, auth_tag = plaintext.split(":")
	if cbc_mac_auth(input_str, iv, mac_key, blocksize, auth_tag):
		print "Plaintext: ", input_str
	else:
		return "Verification failed, so nothing for you"
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Authenticated-Encryption/AE-with-MACs/MAC-then-Encrypt/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/MAC-then-Encrypt/README.md#sending-messages-securely-using-mac-then-encrypt
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/MAC-then-Encrypt/README.md
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AE-with-MACs/MAC-then-Encrypt/README.md#authentication-through-mac-then-encrypt

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
