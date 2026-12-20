# JWT Algorithm Confusion to Account Takeover: RS256→HS256, JKU Injection & kid SQLi

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-17A107240D67D8C9`
> Repository: url/blogs-jsmon-sh-3ddaf77244
> Original path: https://blogs.jsmon.sh/jwt-algorithm-confusion-to-account-takeover-rs256-hs256-jku-injection-kid-sqli/
> Source: https://blogs.jsmon.sh/jwt-algorithm-confusion-to-account-takeover-rs256-hs256-jku-injection-kid-sqli/
> License: not stated
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `rsa`
**Platform:** Unknown
**Difficulty:** 

## Description

A JWT consists of three Base64URL-encoded components, Header, Payload, and Signature, concatenated by dots. The header declares the algorithm used to sign the token. The server *should* enforce which algorithms are acceptable; the vulnerability arises when it instead trusts the client-supplied alg value. Pro-Tip: JWTs use Base64URL encoding, not standard Base64. This means all + characters are replaced with -, all / characters are replaced with _, and any trailing = padding characters are completely removed. If you are crafting payloads in the terminal or Python, ensure you strip the padding, or the server will reject the token format before it even checks the signature.

## Concept

1. Intercept and Decode Every JWT - Use Burp Suite's JWT Editor extension or jwt_tool to automatically decode and annotate JWTs in traffic. Look for alg, kid, jku, x5u fields. 2. Check Algorithm Flexibility - Swap alg to none, HS256, HS384, RS256 and observe server response. A 200 with different alg = likely vulnerable. Use jwt_tool -X a for automated confusion testing. 3. Test jku/x5u Parameters - Add jku or x5u pointing to Burp Collaborator / interactsh. Fire the token and check for outbound HTTP. If callbacks arrive → confirmed SSRF/injection vector. 4. Fuzz the kid Parameter - Inject SQLi payloads: single quote, UNION SELECT, time-based ('; WAITFOR DELAY '0:0:5'-- -). Also try path trave

## Objective

Reproduce the documented solution for JWT Algorithm Confusion to Account Takeover: RS256→HS256, JKU Injection & kid SQLi and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- JWT Internals: A Technical Primer

## Tools

burpsuite, python, file, hashcat, openssl

## Phases

### analysis: JWT Internals: A Technical Primer

A JWT consists of three Base64URL-encoded components, Header, Payload, and Signature, concatenated by dots. The header declares the algorithm used to sign the token. The server *should* enforce which algorithms are acceptable; the vulnerability arises when it instead trusts the client-supplied alg value. Pro-Tip: JWTs use Base64URL encoding, not standard Base64. This means all + characters are replaced with -, all / characters are replaced with _, and any trailing = padding characters are comple

**Expected:** // Decoded JWT Header (RS256 — asymmetric)
{
  "alg": "RS256",   // RSA-SHA256 — uses public/private key pair
  "typ": "JWT",
  "kid": "key-2025-01"  // Key ID — used to look up signing key
}

// Decoded JWT Payload
{
  "sub":  "user_9821",
  "role": "user",
  "iat":  1744473600,
  "exp":  1744560000
}

## Source

- Repository: `url/blogs-jsmon-sh-3ddaf77244`
- Path: `https://blogs.jsmon.sh/jwt-algorithm-confusion-to-account-takeover-rs256-hs256-jku-injection-kid-sqli/`
- Commit: ``
- URL: https://blogs.jsmon.sh/jwt-algorithm-confusion-to-account-takeover-rs256-hs256-jku-injection-kid-sqli/

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
