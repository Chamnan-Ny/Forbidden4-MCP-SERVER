# ElGamal Encryption - Decryption

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-048AACD48EA3ACFA`
> Repository: ashutosh1206/Crypton
> Original path: Elgamal-Encryption/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Elgamal-Encryption/README.md#key-generation
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

This is the first step in the process of transferring a messages securely, between Alice and Bob. In this step, Alice does the following: 1. Selects a Cyclic Group G of order q and generator g. Note that either the cyclic group should be generated over a safe prime p, or the generator g should generate prime-order-subgroups; otherwise it is vulnerable to Small Subgroup Attacks. 2. Generates a random number x such that 1 <= x <= q-1 and assigns it as the private key (Note that q is the group order). 3. Calculates 4. Shares h, g, q as Public Key 5. x is the Private Key which only Alice should know, and that's where the security of the encryption system lies.

## Concept

This is the first step in the process of transferring a messages securely, between Alice and Bob. In this step, Alice does the following: 1. Selects a Cyclic Group G of order q and generator g. Note that either the cyclic group should be generated over a safe prime p, or the generator g should generate prime-order-subgroups; otherwise it is vulnerable to Small Subgroup Attacks. 2. Generates a random number x such that 1 <= x <= q-1 and assigns it as the private key (Note that q is the group order). 3. Calculates 4. Shares h, g, q as Public Key 5. x is the Private Key which only Alice should know, and that's where the security of the encryption system lies.

## Objective

Apply the documented Key Generation technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- This is the first step in the process of transferring a messages securely, between Alice and Bob. In this step, Alice does the following: 1. Selects a Cyclic Group G of order q and
- Key Generation
- Bob receives Alice's Public Key and encrypts the message that he wants to send to Alice as follows: 1. Selects a random number y such that 1 1, c2) as the ciphertext
- Encryption
- Alice receives (c1, c2), we can write them as: 1. Alice then calculates the following to get the shared secret s: 2. To get back the message m from c2, Alice does the following:
- Decryption

## Tools

python

## Phases

### analysis: Recognize Decryption

Alice receives (c1, c2), we can write them as: 1. Alice then calculates the following to get the shared secret s: 2. To get back the message m from c2, Alice does the following:

### exploitation: Decryption

Apply the documented decryption technique with challenge-specific parameters and inspect the result.

```python
def _decrypt(ciphertext, privkey):
	c1, c2 = ciphertext
	g = privkey.g
	p = privkey.p
	x = privkey.x
	s = pow(c1, x, p)
	m = (c2*inverse(s, p)) % p
	return m
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Elgamal-Encryption/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Elgamal-Encryption/README.md#key-generation
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Elgamal-Encryption/README.md
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Elgamal-Encryption/README.md#encryption
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Elgamal-Encryption/README.md#decryption

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
