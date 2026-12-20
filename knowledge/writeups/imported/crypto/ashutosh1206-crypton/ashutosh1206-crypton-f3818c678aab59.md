# Unpadded RSA Digital Signatures - Signature Verification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-B104B92F7245491F`
> Repository: ashutosh1206/Crypton
> Original path: Digital-Signatures/Unpadded-RSA-Digital-Signatures/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/Unpadded-RSA-Digital-Signatures/README.md#signature-generation
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Step-1*: Alice calculates the hash of the message M to be signed using a hashing algorithm agreed upon, let it be H(M). Step-2*: She then converts the message string M to long integer (Can be done using pycrypto) Step-3*: Key Generation Generates two large primes p and q using a *strong* pseudo-random number generator (This step is similar to encryption in RSA). Step-4*: Calculates n=p*q, , a public key exponent e and . (e, n) together makes the public key and (d, n) is the private key, which ofcourse, only Alice knows. Step-5*: Alice generates the signature as Step-6*: She then sends this signature along with the message M. (e, n) is made public!

## Concept

Step-1*: Alice calculates the hash of the message M to be signed using a hashing algorithm agreed upon, let it be H(M). Step-2*: She then converts the message string M to long integer (Can be done using pycrypto) Step-3*: Key Generation Generates two large primes p and q using a *strong* pseudo-random number generator (This step is similar to encryption in RSA). Step-4*: Calculates n=p*q, , a public key exponent e and . (e, n) together makes the public key and (d, n) is the private key, which ofcourse, only Alice knows. Step-5*: Alice generates the signature as Step-6*: She then sends this signature along with the message M. (e, n) is made public!

## Objective

Apply the documented Signature Verification technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Step-1*: Alice calculates the hash of the message M to be signed using a hashing algorithm agreed upon, let it be H(M). Step-2*: She then converts the message string M to long inte
- Signature Generation
- Step-1*: Now that Bob has Alice's signature of hash of message M, the message M and her public key, he can move forward and verify the signature. Step-2*: Bob calculates and hence
- Signature Verification

## Tools

python

## Phases

### analysis: Recognize Signature Verification

Step-1*: Now that Bob has Alice's signature of hash of message M, the message M and her public key, he can move forward and verify the signature. Step-2*: Bob calculates and hence will get Step-3*: Now Bob calculates hash of the message M as H(M) and checks if it matches with pt obtained above. If it does match then Bob has verified that the person he is communicating is Alice, if it does not match then verification fails.

### exploitation: Signature Verification

Apply the documented signature verification technique with challenge-specific parameters and inspect the result.

```python
def verifier(pubkey, s, M):
	s = bytes_to_long(s)
	n = pubkey.n
	e = pubkey.e
	M = md5(M).digest()
	pt = pow(s, e, n)
	pt = long_to_bytes(pt)
	if pt == M:
		print "Verified!"
	else:
		raise VerificationError("Verification Failed!")
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Digital-Signatures/Unpadded-RSA-Digital-Signatures/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/Unpadded-RSA-Digital-Signatures/README.md#signature-generation
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/Unpadded-RSA-Digital-Signatures/README.md
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/Unpadded-RSA-Digital-Signatures/README.md#signature-verification

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
