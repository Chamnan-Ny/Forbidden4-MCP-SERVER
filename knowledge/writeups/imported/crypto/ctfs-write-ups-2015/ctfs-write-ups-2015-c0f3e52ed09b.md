# ASIS Quals CTF 2015: Golden Metal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DC2733471EC5F194`
> Repository: ctfs/write-ups-2015
> Original path: asis-quals-ctf-2015/crypto/golden-metal/README.md
> Source: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/crypto/golden-metal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `prng`
**Platform:** Asis Quals CTF 2015
**Difficulty:** 

## Description

by elliptic-shiho This challenge is Goldwasser–Micali cryptosystem. so, this is a factoring challenge! I've used the msieve to factorization. p , q = 1285380609783825451015579898011805465763518244839, 1358902095093762824984385249873903079031552839163 Now, we can solve the challenge! solver code is here: written by @elliptic_shiho

## Concept

by elliptic-shiho This challenge is Goldwasser–Micali cryptosystem. so, this is a factoring challenge! I've used the msieve to factorization. p , q = 1285380609783825451015579898011805465763518244839, 1358902095093762824984385249873903079031552839163 Now, we can solve the challenge! solver code is here: written by @elliptic_shiho

## Objective

Reproduce the documented solution for ASIS Quals CTF 2015: Golden Metal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Write-up
- Write-up (command 2)

## Tools

python

## Phases

### analysis: Write-up

by elliptic-shiho This challenge is Goldwasser–Micali cryptosystem. so, this is a factoring challenge! I've used the msieve to factorization. p , q = 1285380609783825451015579898011805465763518244839, 1358902095093762824984385249873903079031552839163 Now, we can solve the challenge! solver code is here: written by @elliptic_shiho

Documented artifact:
Mon May 11 09:51:40 2015  Msieve v. 1.52 (SVN Unversioned directory)
Mon May 11 09:51:40 2015  random seeds: c17e5382 d4318f7e
Mon May 11 09:51:40 2015  factoring 1746706403628138819652874617603544146781763497759635411369593250306792101284958553453421021829757 (97 digits)
(snip)
Mon May 11 11:24:41 2015  prp49 factor: 1285380609783825451015579898011805465763518244839
Mon May 11 11:24:41 2015  prp49 factor: 1358902095093762824984385249873903079031552839163
Mon May 11 11:24:41 2015  elapsed time 01:32:47

### analysis: Write-up (command 2)

by elliptic-shiho This challenge is Goldwasser–Micali cryptosystem. so, this is a factoring challenge! I've used the msieve to factorization. p , q = 1285380609783825451015579898011805465763518244839, 1358902095093762824984385249873903079031552839163 Now, we can solve the challenge! solver code is here: written by @elliptic_shiho

```python
p = 1285380609783825451015579898011805465763518244839
q = 1358902095093762824984385249873903079031552839163

d = eval(open("enc.txt").read()[5:])
e = ((p-1)*(q-1)+4)/8

m = ""
for x in d:
  k = pow(x, e, p*q)
  if pow(k, 2, p*q) == x:
    m += "0"
  else:
    m += "1"

print m

print ("%x"%int(m, 2)).decode("hex")
```

## Source

- Repository: `ctfs/write-ups-2015`
- Path: `asis-quals-ctf-2015/crypto/golden-metal/README.md`
- Commit: `172d7cf5cfc238804e127e299868365bec1c19ee`
- URL: https://github.com/ctfs/write-ups-2015/blob/172d7cf5cfc238804e127e299868365bec1c19ee/asis-quals-ctf-2015/crypto/golden-metal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
