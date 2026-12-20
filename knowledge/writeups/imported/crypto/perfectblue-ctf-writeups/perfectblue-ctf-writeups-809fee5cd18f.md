# crypto03

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34C700819153CCE4`
> Repository: perfectblue/ctf-writeups
> Original path: 2020/whitehat-grandprix-2020/crypto03/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/crypto03/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** 2020
**Difficulty:** 

## Description

WhiteHat 2020 Quals: Crypto 03 ============================== We are given a python implementation of some unknown cipher, ciphertext 3de950493ad1c29b5f9ae4ac5587c88ff8a6e18bbd642f2d84ce, key this_is_whitehat, nonce do_not_roll_your_own_crypto and a "salt" once_upon_a_time. Cipher initialization generates four 5-bit numbers a, b, c, d and uses them along with the key, nonce and salt to initialize self.rotor, an array of five 64-bit words. Details of this do not matter. During encryption self.rotor is used like a duplex sponge: Where permute is the unkeyed permutation from Ascon. Solution ======== All we have to do is guess the value of a, b, c, d and reverse encrypt(): For full solution see oracle2.py. Run it with pypy for faster execution.

## Concept

WhiteHat 2020 Quals: Crypto 03 ============================== We are given a python implementation of some unknown cipher, ciphertext 3de950493ad1c29b5f9ae4ac5587c88ff8a6e18bbd642f2d84ce, key this_is_whitehat, nonce do_not_roll_your_own_crypto and a "salt" once_upon_a_time. Cipher initialization generates four 5-bit numbers a, b, c, d and uses them along with the key, nonce and salt to initialize self.rotor, an array of five 64-bit words. Details of this do not matter. During encryption self.rotor is used like a duplex sponge: Where permute is the unkeyed permutation from Ascon. Solution ======== All we have to do is guess the value of a, b, c, d and reverse encrypt(): For full solution see oracle2.py. Run it with pypy for faster execution.

## Objective

Reproduce the documented solution for crypto03 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
# pseudocode
def encrypt(plaintext):
	ciphertext = []
	for block in plaintext:
		rotor[0] ^= block
		ciphertext.append(rotor[0])
		permute(rotor, c)
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
# pseudocode
def decrypt(ciphertext):
	plaintext = []
	for block in ciphertext:
		block ^= rotor[0]
		rotor[0] ^= block
		plaintext.append(block)
		permute(rotor, c)

def guess():
	for abcd in generate_all_abcd():
		c = Cipher(key, nonce, salt, abcd)
		plaintext = c.decrypt(ciphertext)
		if all_ascii(plaintext):
			print(plaintext)
```

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2020/whitehat-grandprix-2020/crypto03/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2020/whitehat-grandprix-2020/crypto03/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
