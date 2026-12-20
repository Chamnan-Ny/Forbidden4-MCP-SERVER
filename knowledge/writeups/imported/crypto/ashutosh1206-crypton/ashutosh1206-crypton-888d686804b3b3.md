# ElGamal Signature Scheme - Signature Verification

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-96DE10DE584D24DB`
> Repository: ashutosh1206/Crypton
> Original path: Digital-Signatures/ElGamal-Signatures/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/ElGamal-Signatures/README.md#key-generation
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

In this step, Alice does the following: 1. Selects a random integer k such that 1 < k < p-2 and GCD(k, p-1) = 1 2. Calculates r as: 3. Calculates hash of the message m to be signed as H(m), where H() is a secure hashing algorithm agreed upon by both signer and verifier. 4. Calculates signature s as 4. Shares r, s, m

## Concept

In this step, Alice does the following: 1. Selects a random integer k such that 1 < k < p-2 and GCD(k, p-1) = 1 2. Calculates r as: 3. Calculates hash of the message m to be signed as H(m), where H() is a secure hashing algorithm agreed upon by both signer and verifier. 4. Calculates signature s as 4. Shares r, s, m

## Objective

Apply the documented Signature Verification technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- This step is done by the signer- Alice. Alice's Public and Private keys are generated using the following steps: 1. Selects a Cyclic Group G of order p and generator g 2. Chooses a
- Key Generation
- In this step, Alice does the following: 1. Selects a random integer k such that 1 < k < p-2 and GCD(k, p-1) = 1 2. Calculates r as: 3. Calculates hash of the message m to be signed
- Signature Generation
- Bob, after receiving public key and signature values, computes the following for verification: 1. Computes H(m) 2. Checks if 3. Proof Step-2 is true for valid signatures because We
- Signature Verification

## Tools

python

## Phases

### analysis: Recognize Signature Verification

Bob, after receiving public key and signature values, computes the following for verification: 1. Computes H(m) 2. Checks if 3. Proof Step-2 is true for valid signatures because We have from Fermat's Little Theorem that when GCD(g, p) == 1: Therefore we can write: And hence

### exploitation: Signature Verification

Apply the documented signature verification technique with challenge-specific parameters and inspect the result.

```python
def verify(message, s, r, y, p, g):
	try:
		assert r > 0 and r  0 and s < p-1
		h = hashlib.md5(message).hexdigest()
		assert pow(g, h, p) == (pow(r, s, p)*pow(y, r, p)) % p
		print "Signature successfully verified!"
	except:
		raise VerificationError("Invalid Signature!")
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Digital-Signatures/ElGamal-Signatures/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/ElGamal-Signatures/README.md#key-generation
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/ElGamal-Signatures/README.md
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/ElGamal-Signatures/README.md#signature-generation
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Digital-Signatures/ElGamal-Signatures/README.md#signature-verification

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
