# AES-GCM - Authentication Tag generation in AES-GCM

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC9E2546490F34DA`
> Repository: ashutosh1206/Crypton
> Original path: Authenticated-Encryption/AES-GCM/README.md
> Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AES-GCM/README.md#encryption-in-aes-gcm
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** CTF Skills
**Difficulty:** 

## Description

The process of generating Authentication Tag in AES-GCM is an Encrypt-then-MAC construction, and Wegman-Carter MAC with a few tweaks is used for generating Authentication Tag.

## Concept

The process of generating Authentication Tag in AES-GCM is an Encrypt-then-MAC construction, and Wegman-Carter MAC with a few tweaks is used for generating Authentication Tag.

## Objective

Apply the documented Authentication Tag generation in AES-GCM technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- Encryption in AES-GCM is almost the same as AES-CTR mode of encryption. Let us look at how plaintext is encrypted using AES-CTR:
- Encryption in AES-GCM
- The process of generating Authentication Tag in AES-GCM is an Encrypt-then-MAC construction, and Wegman-Carter MAC with a few tweaks is used for generating Authentication Tag.
- Authentication Tag generation in AES-GCM

## Tools

python

## Phases

### analysis: Recognize Authentication Tag generation in AES-GCM

The process of generating Authentication Tag in AES-GCM is an Encrypt-then-MAC construction, and Wegman-Carter MAC with a few tweaks is used for generating Authentication Tag.

### exploitation: Authentication Tag generation in AES-GCM

Apply the documented authentication tag generation in aes-gcm technique with challenge-specific parameters and inspect the result.

```python
def mod_polynomial_mult(self, a, b, p):
        """
        Multiplication of polynomials a.b modulo an irreducible polynomial p over GF(2**128)
        Assertion: a, b must already belong to the Galois Field GF(2**128)
        """
        assert len(bin(a)[2:]) > 128:
                        result = result ^ p
        return result

def authtag_gen(self, ciphertext1):
        """
        Generating auth-tag using ciphertext and associated data 
        """
        ciphertext = [str2int(ciphertext1[i:i+16]) for i in range(0, len(ciphertext1), 16)]
        associated_data = [str2int(self.associated_data[i:i+16]) for i in range(0, len(self.associated_data), 16)]

        obj1 = AES.new(self.key, AES.MODE_ECB)

        # Step-1: Secret String Generation
        H = str2int(obj1.encrypt("\x00"*16))
        X = 0
        p = (1<<128) + (1<<7) + (1<<2) + (1<<1) + 1
        
        # Step-2: Modular Polynomial Multiplication of Associated Data blocks with H
        for i in range(len(associated_data)):
                X = self.mod_polynomial_mult(X, associated_data[i], p)

        # Step-3: Modular Polynomial Multiplication of Ciphertext blocks with H
        for i in range(len(ciphertext)):
                X = self.mod_polynomial_mult(X, ciphertext[i], p)

        # Step-4: Modular Polynomial Multiplication of H with (bit length of A concatenated with bit length of C)
        la = bin(len(self.associated_data))[2:].zfill(64)
        lc = bin(len(ciphertext1))[2:].zfill(64)
        res = int(la + lc, 2)
        S = self.mod_polynomial_mult(X, res, p)

        # Step-5: XORing S with E(J0) ie. XORing S obtained above with ciphertext of (iv || ctr)
        obj1 = AES.new(self.key, AES.MODE_ECB)
        construct_nctr = bin2str(str2bin(self.nonce) + "0"*32)
        T = S ^ str2int(obj1.encrypt(construct_nctr))

        return int2str(T)
```

## Source

- Repository: `ashutosh1206/Crypton`
- Path: `Authenticated-Encryption/AES-GCM/README.md`
- Commit: `30c090647c110cf76c068e4b1fdfd158032b44a6`
- URL: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AES-GCM/README.md#encryption-in-aes-gcm
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AES-GCM/README.md
- Source: https://github.com/ashutosh1206/Crypton/blob/30c090647c110cf76c068e4b1fdfd158032b44a6/Authenticated-Encryption/AES-GCM/README.md#authentication-tag-generation-in-aes-gcm

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
