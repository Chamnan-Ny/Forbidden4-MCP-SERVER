# myTLS - Google CTF 2023 Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-76AEE2B440FA30DA`
> Repository: google/google-ctf
> Original path: 2023/quals/crypto-mytls/solution/README.md
> Source: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/crypto-mytls/solution/README.md
> License: Apache-2.0
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `aes`
**Platform:** 2023
**Difficulty:** 

## Description

The challenge implements a custom protocol for communicating between a client and a server. It's similar to TLS 1.2 with the protocol TLS_ECDH_RSA_WITH_AES_256_CBC_SHA and provides mutual authentication as well as confidentiality, integrity and forward secrecy.

## Concept

The challenge implements a custom protocol for communicating between a client and a server. It's similar to TLS 1.2 with the protocol TLS_ECDH_RSA_WITH_AES_256_CBC_SHA and provides mutual authentication as well as confidentiality, integrity and forward secrecy.

## Objective

Reproduce the documented solution for myTLS - Google CTF 2023 Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- The attack

## Tools

file

## Phases

### exploitation: The attack

The protocol is as follows as follows: The shared secret is by the server is computed with: and by the client with: (Note: HKDF is a key derivation function, the is the exponentiation operation needed for Diffie Hellman, see server.py for details). One might notice that a client that has the server keypair and the public key of the peer they intend to impersonate can compute the same shared secret of the server, therefore authenticating successfully and impersonating the peer. This allows an att

Documented artifact:
CLIENT                          SERVER
                   

client random      ----->
                   
public key
                        

HMAC('client myTLS
     successful!') ----->

**Expected:** HKDF(client_eph_pub**server_eph_priv||client_pub**server_priv||
     client_random||server_random)
...
HKDF(server_eph_pub**client_eph_priv||server_pub**client_priv||
     client_random||server_random)

## Source

- Repository: `google/google-ctf`
- Path: `2023/quals/crypto-mytls/solution/README.md`
- Commit: `3aae686bc6fc976304c7d50b9c3b6b6ada3613a7`
- URL: https://github.com/google/google-ctf/blob/3aae686bc6fc976304c7d50b9c3b6b6ada3613a7/2023/quals/crypto-mytls/solution/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
