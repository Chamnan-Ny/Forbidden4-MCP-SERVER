# sol

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-720E22CF9D0EFD95`
> Repository: RPISEC/HackTheVote
> Original path: 2016/reversing/slowdown/sol/README.md
> Source: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/reversing/slowdown/sol/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** 2016
**Difficulty:** 

## Description

Slowdown General* The new lib generates RSA prime p in a rand() loop until it's "prime", causing the slowdown. It uses srand(time), so you can predict the rand seed. Search seeds until you find the right p. You can check that it's the right p by verifying that it divides N evenly. Then just generate a private key to ssh into the server and get the flag. Steps:

## Concept

Slowdown General* The new lib generates RSA prime p in a rand() loop until it's "prime", causing the slowdown. It uses srand(time), so you can predict the rand seed. Search seeds until you find the right p. You can check that it's the right p by verifying that it divides N evenly. Then just generate a private key to ssh into the server and get the flag. Steps:

## Objective

Reproduce the documented solution for sol and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
gcc find_seed.c -lssl -lcrypto -o find_seed
./find_seed
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** asn1=SEQUENCE:rsa_key

[rsa_key]
version=INTEGER:0
modules=INTEGER:
pubExp=INTEGER:
privExp=INTEGER:
p=INTEGER:
q=INTEGER:
e1=INTEGER:$(d mod p-1)
e2=INTEGER:$(d mod q-1)
coeff=INTEGER:$(p^1 mod q)

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
./gen_privkey.sh
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
ssh -i ./id_rsa slowdown@p.rpis.ec cat flag
```

## Source

- Repository: `RPISEC/HackTheVote`
- Path: `2016/reversing/slowdown/sol/README.md`
- Commit: `266fab23b441169435aa9fbaa8814cf33250b293`
- URL: https://github.com/RPISEC/HackTheVote/blob/266fab23b441169435aa9fbaa8814cf33250b293/2016/reversing/slowdown/sol/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
