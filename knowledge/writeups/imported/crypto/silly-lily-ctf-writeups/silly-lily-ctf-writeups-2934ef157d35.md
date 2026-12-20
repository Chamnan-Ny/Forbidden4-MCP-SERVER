# yors-truly

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-61C4C9F98797F238`
> Repository: silly-lily/CTF-Writeups
> Original path: 2024_wolvctf/crypto/yors-truly/README.md
> Source: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_wolvctf/crypto/yors-truly/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** 2024 Wolvctf
**Difficulty:** 

## Description

I have encrypted some text but it seems I have lost the key! Can you find it? Challenge Files: yors-truly.py

## Concept

Reproduce the documented solution for yors-truly and recover the flag.

## Objective

Reproduce the documented solution for yors-truly and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 2/2 snippets parsed; none executed.

## Indicators

- Encryption
- Deriving The Key
- Computing the Key

## Tools

python, file

## Phases

### analysis: Encryption

Looking at the challenge file, the plaintext is XORed with the key and then base64 encoded to make the ciphertext:

```python
# yors-truly.py
ciphertext_b64 = base64.b64encode(byte_xor(key.encode(), plaintext.encode()))

ciphertext_decoded = base64.b64decode("NkMHEgkxXjV/BlN/ElUKMVZQEzFtGzpsVTgGDw==")
```

### analysis: Deriving The Key

We can use the properties of XOR to manipulate the ciphertext equation to solve for the key:

Documented artifact:
\{2}
&ct = key \oplus pt\\
&ct \oplus key = (key \oplus) pt \oplus key\\
&ct \oplus key = (pt \oplus key) \oplus key\\
&ct \oplus key = pt \oplus (key \oplus key)\\
&ct \oplus key = pt \oplus 0\\
&ct \oplus key = pt\\
&(ct \oplus key) \oplus ct = pt \oplus ct\\
&(key \oplus ct) \oplus ct = pt \oplus ct\\
&key \oplus (ct \oplus ct) = pt \oplus ct\\
&key \oplus 0 = pt \oplus ct\\
&key = pt \oplus ct\\
\

### analysis: Computing the Key

We XOR the ciphertext with the plaintext to get the key:

```python
# yors-truly.py
key = byte_xor(ciphertext_decoded, plaintext.encode())
key = key.decode()
print(key)
```

## Source

- Repository: `silly-lily/CTF-Writeups`
- Path: `2024_wolvctf/crypto/yors-truly/README.md`
- Commit: `052e8f003ca8db06134b81e7b776fc086280b930`
- URL: https://github.com/silly-lily/CTF-Writeups/blob/052e8f003ca8db06134b81e7b776fc086280b930/2024_wolvctf/crypto/yors-truly/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
