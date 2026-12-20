# Rotten

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-A8C400A6626C9893`
> Repository: silly-lily/CTF-Writeups
> Original path: 2025_CTF_CIT/Crypto/Rotten/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_CTF_CIT/Crypto/Rotten/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `classical_ciphers`
**Platform:** 2025 CTF CIT
**Difficulty:** 

## Description

The ciphertext was encrypted using the caesar cipher: Since we know that the flag format is CIT{...}, we can subtract the first letter of the ciphertext with the first letter of flag to compute the key:

## Concept

Reproduce the documented solution for Rotten and recover the flag.

## Objective

Reproduce the documented solution for Rotten and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Deriving the key
- Deriving the key (command 2)
- Decryption
- Flag

## Tools

python

## Phases

### analysis: Deriving the key

The ciphertext was encrypted using the caesar cipher: Since we know that the flag format is CIT{...}, we can subtract the first letter of the ciphertext with the first letter of flag to compute the key:

Documented artifact:
\{2}
& ct_i := pt_{i}+k \pmod{26}
\

### analysis: Deriving the key (command 2)

The ciphertext was encrypted using the caesar cipher: Since we know that the flag format is CIT{...}, we can subtract the first letter of the ciphertext with the first letter of flag to compute the key:

Documented artifact:
\{2}
& ct_0-pt_{0} = (pt_{0}+k)-pt_{0} = k \pmod{26}
\

### exploitation: Decryption

To decrypt, we subtract the ciphertext with the key to get the flag:

Documented artifact:
\{2}
& pt_{i} := ct_{i}-k \pmod{26}
\

### flag_recovery: Flag

To decrypt, each character was first converted to its alphabet index using ord(), the shift was reversed, and then it was converted back to a letter using chr():

```python
# soln.py
ascii_val = ord(c.upper())
c_val = ascii_val-ord('A')

new_c_val = (c_val-key)%26
new_ascii_val = (c_val-key)%26+ord('A')

new_c = chr(new_ascii_val)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2025_CTF_CIT/Crypto/Rotten/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2025_CTF_CIT/Crypto/Rotten/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
