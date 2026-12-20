# RSA Signatures with PKCS#1 v1.5 Scheme - Verifying Signatures

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-1789B788A2430227`
> Repository: ashutosh1206/Crypton
> Original path: Digital-Signatures/PKCS#1-v1.5-Padded-RSA-Digital-Signature/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/PKCS#1-v1.5-Padded-RSA-Digital-Signature/README.md#signature-generation
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The initial steps are the same as verification in Unpadded-RSA-Digital-Signatures, just that after exponentiating the signature with e modulo n, the verifier checks the padding in the resultant string, since it is supposed to be as per PKCS#1 v1.5 standards. Here is a trivial and vulnerable implementation of the same: Verification functions like the one implemented above are vulnerable to e = 3 Bleichenbacher's Signature Forgery, we will discuss the attack separately. The vulnerability lies in the fact that the verification function does not check if the padding bytes between \x00\x01 and \x00 + ASN.1 is really FF or not, it simply unpads it without checking.

## Concept

The initial steps are the same as verification in Unpadded-RSA-Digital-Signatures, just that after exponentiating the signature with e modulo n, the verifier checks the padding in the resultant string, since it is supposed to be as per PKCS#1 v1.5 standards. Here is a trivial and vulnerable implementation of the same: Verification functions like the one implemented above are vulnerable to e = 3 Bleichenbacher's Signature Forgery, we will discuss the attack separately. The vulnerability lies in the fact that the verification function does not check if the padding bytes between \x00\x01 and \x00 + ASN.1 is really FF or not, it simply unpads it without checking.

## Objective

Apply the documented Signature Generation technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- As we know that data is first hashed and then signed using the private key of the one who is signing it, to obtain the signature. This method is vulnerable to Blinding Attack. So P
- Signature Generation
- The initial steps are the same as verification in Unpadded-RSA-Digital-Signatures, just that after exponentiating the signature with e modulo n, the verifier checks the padding in
- Verifying Signatures

## Tools

python

## Phases

### analysis: Recognize Verifying Signatures

The initial steps are the same as verification in Unpadded-RSA-Digital-Signatures, just that after exponentiating the signature with e modulo n, the verifier checks the padding in the resultant string, since it is supposed to be as per PKCS#1 v1.5 standards. Here is a trivial and vulnerable implementation of the same: Verification functions like the one implemented above are vulnerable to e = 3 Bleichenbacher's Signature Forgery, we will discuss the attack separately. The vulnerability lies in the fact that the verification function does not check if the padding bytes between \x00\x01 and \x00 + ASN.1 is really FF or not, it simply unpads it without checking.

### exploitation: Verifying Signatures

Apply the documented verifying signatures technique with challenge-specific parameters and inspect the result.

```python
HASH_ASN1 = {  
    '\x30\x20\x30\x0c\x06\x08\x2a\x86\x48\x86\xf7\x0d\x02\x05\x05\x00\x04\x10'.encode("hex").decode("hex"): 'MD5',
    '\x30\x21\x30\x09\x06\x05\x2b\x0e\x03\x02\x1a\x05\x00\x04\x14'.encode("hex").decode("hex"): 'SHA-1',
    '\x30\x31\x30\x0d\x06\x09\x60\x86\x48\x01\x65\x03\x04\x02\x01\x05\x00\x04\x20'.encode("hex").decode("hex"): 'SHA-256',
    '\x30\x41\x30\x0d\x06\x09\x60\x86\x48\x01\x65\x03\x04\x02\x02\x05\x00\x04\x30'.encode("hex").decode("hex"): 'SHA-384',
    '\x30\x51\x30\x0d\x06\x09\x60\x86\x48\x01\x65\x03\x04\x02\x03\x05\x00\x04\x40'.encode("hex").decode("hex"): 'SHA-512',
}

def _find_method_hash(s):
	for i in HASH_ASN1:
		if s.startswith(i):
			return (HASH_ASN1[i], s[len(i):])
	raise VerificationError('Signature Verification Failed!')

def _get_hash(algo, s):
	if algo == "MD5":
		h = MD5.new()
		h.update(s)
		return h.digest()
	elif algo == "SHA-1":
		h = SHA.new()
		h.update(s)
		return h.digest()
	elif algo == "SHA-256":
		h = SHA256.new()
		h.update(s)
		return h.digest()
	elif algo == "SHA-384":
		h = SHA384.new()
		h.update(s)
		return h.digest()
	elif algo == "SHA-512":
		h = SHA512.new()
		h.update(s)
		return h.digest()
		
def verifier(key, signature, message):
	signature = int(signature, 16)
	e = key.e
	print "e: ", e
	n = key.n
	asn1_data = long_to_bytes(pow(signature, e, n))

	if asn1_data[0] != "\x00":
		asn1_data = "\x00" + asn1_data
	
	if asn1_data[:2] != "\x00\x01":
		raise VerificationError("Signature Verification Failed!")
	else:
		asn1_data = asn1_data[2:]
		index = asn1_data.find('\x00')
		
		if index == -1:
			raise VerificationError("Signature Verification Failed!")
		
		asn1_data = asn1_data[index+1:]
		hash_algo, hash_str = _find_method_hash(asn1_data)
		print hash_algo, hash_str.encode("hex")

		hash_message = _get_hash(hash_algo, message)
		if hash_message != hash_str:
			raise VerificationError("Signature Verification Failed!")
	print "Signature Verified!"
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Digital-Signatures/PKCS#1-v1.5-Padded-RSA-Digital-Signature/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/PKCS#1-v1.5-Padded-RSA-Digital-Signature/README.md#signature-generation
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/PKCS#1-v1.5-Padded-RSA-Digital-Signature/README.md
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/PKCS#1-v1.5-Padded-RSA-Digital-Signature/README.md#verifying-signatures

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
