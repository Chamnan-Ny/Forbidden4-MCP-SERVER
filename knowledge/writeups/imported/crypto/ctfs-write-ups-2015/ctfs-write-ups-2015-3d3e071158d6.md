# Pragyan CTF 2015: The Impossible

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-34F3A7301EA26897`
> Repository: ctfs/write-ups-2015
> Original path: pragyan-ctf-2015/crypto/the_impossible/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/the_impossible/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `general`
**Platform:** Pragyan CTF 2015
**Difficulty:** 

## Description

by polym We are given a ciphertext and a clue: The clue hints that we get the nth successor of the letter in the alphabet, depending on the index n+1 of this ciphertext. Proof of concept is trans.py: The flag is deltaatpragyan.

## Concept

by polym We are given a ciphertext and a clue: The clue hints that we get the nth successor of the letter in the alphabet, depending on the index n+1 of this ciphertext. Proof of concept is trans.py: The flag is deltaatpragyan.

## Objective

Reproduce the documented solution for Pragyan CTF 2015: The Impossible and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python

## Phases

### analysis: Write-up

by polym We are given a ciphertext and a clue: The clue hints that we get the nth successor of the letter in the alphabet, depending on the index n+1 of this ciphertext. Proof of concept is trans.py: The flag is deltaatpragyan.

```bash
cat clue.py
#!/usr/bin/python

i = 1
while (i>0):
	print i
	i = i + 1

# i feel so sad for you if you couldn't find the clue :-(
cat encrypt
sfblvmlhyhpgrudnntagfxstbgxyk
```

### analysis: Write-up (command 2)

by polym We are given a ciphertext and a clue: The clue hints that we get the nth successor of the letter in the alphabet, depending on the index n+1 of this ciphertext. Proof of concept is trans.py: The flag is deltaatpragyan.

```bash
python trans.py
thepassphraseisdeltaatpragyan
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `pragyan-ctf-2015/crypto/the_impossible/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/pragyan-ctf-2015/crypto/the_impossible/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
