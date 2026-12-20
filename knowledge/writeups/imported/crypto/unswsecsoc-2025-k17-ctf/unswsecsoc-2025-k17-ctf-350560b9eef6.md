# layers

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-D7E55E0E6812062E`
> Repository: unswsecsoc/2025-k17-ctf
> Original path: crypto/layers/writeup.md
> Source: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/crypto/layers/writeup.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** 2025 K 17 CTF
**Difficulty:** 

## Description

The encryption scheme for this challenge is, given a plaintext m, we AES encrypt it to get c and send $(\frac1r \mod n, r^ec^e\mod n, r^dc^d\mod n)$, for some randomly generated number r. The third element is a "signature" which is verified, when exponentiated with $e$ and multiplied with $\frac1r$, that the result is $c$ (which can be found by decrypting the second element) and the second element is the RSA encryption. $\frac1r$ is meant as a salt. We're given a decryption for this scheme which does the verification first before decrypting (but not printing the output). This is a possible setup for a padding oracle attack. It seems like we can't send arbitrary messages, but one key observation is that because we're given the signature, we can find the original message by raising the third element of the given tuple to the power of $e = 65537$ and then multiplying by the first element. W

## Concept

The encryption scheme for this challenge is, given a plaintext m, we AES encrypt it to get c and send $(\frac1r \mod n, r^ec^e\mod n, r^dc^d\mod n)$, for some randomly generated number r. The third element is a "signature" which is verified, when exponentiated with $e$ and multiplied with $\frac1r$, that the result is $c$ (which can be found by decrypting the second element) and the second element is the RSA encryption. $\frac1r$ is meant as a salt. We're given a decryption for this scheme which does the verification first before decrypting (but not printing the output). This is a possible setup for a padding oracle attack. It seems like we can't send arbitrary messages, but one key observation is that because we're given the signature, we can find the original message by raising the third element of the given tuple to the power of $e = 65537$ and then multiplying by the first element. W

## Objective

Reproduce the documented solution for layers and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```py
return unpad(AES.new(self.aes_key, AES.MODE_CBC, iv).decrypt(ciphertext), 16)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```py
else:
            print("NAY!")
    except:
        print(f"what is bro doing 💀")
```

## Source

- Repository: `unswsecsoc/2025-k17-ctf`
- Path: `crypto/layers/writeup.md`
- Commit: `87a8b7fa3a11676233f64ab30f1a040f182fcebc`
- URL: https://github.com/unswsecsoc/2025-k17-ctf/blob/87a8b7fa3a11676233f64ab30f1a040f182fcebc/crypto/layers/writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
