# ECDSA with related keys crypto challenge

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8EC6A88E89820739`
> Repository: google/google-ctf
> Original path: 2021/quals/crypto-tonality/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/crypto-tonality/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `elliptic_curve`
**Platform:** 2021
**Difficulty:** 

## Description

The server (challenge directory) presents two messages (m0, m1) and a public ECDSA key. It signs m0 using the related private key a*sk, where the scalar a is given by the client. The server returns the flag when the client presents a forged signature (r, s) for m1, which verifies under the original public key. An attack for this scheme is described in "On the Security of the Schnorr Signature Scheme and DSA against Related-Key Attacks" by Hiraku Morita and Jacob C.N. Schuldt and Takahiro Matsuda and Goichiro Hanaoka and Tetsu Iwata. The attack is implemented in challenge/challenger/challenger_test.go and in healthcheck/healthcheck.py.

## Concept

The server (challenge directory) presents two messages (m0, m1) and a public ECDSA key. It signs m0 using the related private key a*sk, where the scalar a is given by the client. The server returns the flag when the client presents a forged signature (r, s) for m1, which verifies under the original public key. An attack for this scheme is described in "On the Security of the Schnorr Signature Scheme and DSA against Related-Key Attacks" by Hiraku Morita and Jacob C.N. Schuldt and Takahiro Matsuda and Goichiro Hanaoka and Tetsu Iwata. The attack is implemented in challenge/challenger/challenger_test.go and in healthcheck/healthcheck.py.

## Objective

Reproduce the documented solution for ECDSA with related keys crypto challenge and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- How to rebuild the server
- How to run the challenge unit tests
- How to debug healthcheck.py

## Tools

python

## Phases

### analysis: How to rebuild the server

Perform the documented How to rebuild the server step.

```bash
make -C challenge
```

### analysis: How to run the challenge unit tests

Perform the documented How to run the challenge unit tests step.

```bash
cd challenge
go test -v ./challenger
```

### analysis: How to debug healthcheck.py

Disable the healthcheck in challenge.yaml, and re-deploy the server: Start port-forwarding to the challenge container: Run healthcheck.py and connect to the forwarded port:

```bash
cd healthcheck
python3 healthcheck.py --port XXXXXX
```

**Expected:** $ kctf chal start
...
$ kctf chal debug port-forward
[*] starting port-forward, ctrl+c to exit
Forwarding from 127.0.0.1:XXXXXX -> 1337

## Source

- Repository: `google/google-ctf`
- Path: `2021/quals/crypto-tonality/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2021/quals/crypto-tonality/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
