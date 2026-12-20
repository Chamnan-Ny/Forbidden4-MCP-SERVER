# JWT authentication bypass via kid header path traversal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BAA60F96D1C3D80E`
> Repository: siunam321/CTF-Writeups
> Original path: Portswigger-Labs/JWT/JWT-6/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/JWT/JWT-6/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** Unknown
**Difficulty:** 

## Description

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: JWT authentication bypass via kid header path traversal! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Concept

Welcome to my another writeup! In this Portswigger Labs lab, you'll learn: JWT authentication bypass via kid header path traversal! Without further ado, let's dive in. Overall difficulty for me (From 1-10 stars): ★☆☆☆☆☆☆☆☆☆

## Objective

Reproduce the documented solution for JWT authentication bypass via kid header path traversal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Exploitation

## Tools

python, file

## Phases

### exploitation: Exploitation

Login as user wiener: Session cookie: In the previous labs, we found that the session cookie is using JWT(JSON Web Token) to handle sessions. Let's copy and paste that to token.dev, which is encode or decode JWT string: As you can see, in the header's alg, it's using an algorithm called HS256(HMAC + SHA-256), which is a symmetric algorithm. In the lab's background, it said: In order to verify the signature, the server uses the kid parameter in JWT header to fetch the relevant key from its filesy

Documented artifact:
┌──(root🌸siunam)-[~/ctf/Portswigger-Labs/JWT]
└─# python3        
Python 3.10.9 (main, Dec  7 2022, 13:47:07) [GCC 12.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from base64 import b64encode
>>> 
>>> print(b64encode(b'\x00'))
b'AA=='

**Expected:** eyJraWQiOiI4ODJkMTIwMC02MTk1LTRkYzEtYTBmNS05NTMyMmUyYjBhMjEiLCJhbGciOiJIUzI1NiJ9.eyJpc3MiOiJwb3J0c3dpZ2dlciIsInN1YiI6IndpZW5lciIsImV4cCI6MTY3MjA1NDk2N30.7cv6vxO0J1BBocVXBQlmDrKdXDGKmQsvQ-4A7Du46PY

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `Portswigger-Labs/JWT/JWT-6/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/Portswigger-Labs/JWT/JWT-6/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
