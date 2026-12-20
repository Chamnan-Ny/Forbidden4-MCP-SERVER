# Algorithm confusion attacks

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9990EF34DAA74617`
> Repository: url/portswigger-net-5234a599f3
> Original path: https://portswigger.net/web-security/jwt/algorithm-confusion
> Source: https://portswigger.net/web-security/jwt/algorithm-confusion
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Unknown
**Difficulty:** 

## Description

JWTs can be signed using a range of different algorithms. Some of these, such as HS256 (HMAC + SHA-256) use a "symmetric" key. This means that the server uses a single key to both sign and verify the token. Clearly, this needs to be kept secret, just like a password. Other algorithms, such as RS256 (RSA + SHA-256) use an "asymmetric" key pair. This consists of a private key, which the server uses to sign the token, and a mathematically related public key that can be used to verify the signature. As the names suggest, the private key must be kept secret, but the public key is often shared so that anybody can verify the signature of tokens issued by the server.

## Concept

JWTs can be signed using a range of different algorithms. Some of these, such as HS256 (HMAC + SHA-256) use a "symmetric" key. This means that the server uses a single key to both sign and verify the token. Clearly, this needs to be kept secret, just like a password. Other algorithms, such as RS256 (RSA + SHA-256) use an "asymmetric" key pair. This consists of a private key, which the server uses to sign the token, and a mathematically related public key that can be used to verify the signature. As the names suggest, the private key must be kept secret, but the public key is often shared so that anybody can verify the signature of tokens issued by the server.

## Objective

Reproduce the documented solution for Algorithm confusion attacks and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Performing an algorithm confusion attack

## Tools

burpsuite, docker

## Phases

### exploitation: Performing an algorithm confusion attack

An algorithm confusion attack generally involves the following high-level steps: 1. Obtain the server's public key 2. Convert the public key to a suitable format 3. Create a malicious JWT with a modified payload and the alg header set to HS256. 4. Sign the token with HS256, using the public key as the secret. In this section, we'll walk through this process in more detail, demonstrating how you can perform this kind of attack using Burp Suite.

## Source

- Repository: `url/portswigger-net-5234a599f3`
- Path: `https://portswigger.net/web-security/jwt/algorithm-confusion`
- Commit: ``
- URL: https://portswigger.net/web-security/jwt/algorithm-confusion

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
