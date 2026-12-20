# SANS Holiday Hack Challenge '25

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-27E7578A58D239F9`
> Repository: JoeLipinski/CTF-Writeups
> Original path: markdown/SANS Holiday Hack Challenge '25/Rogue Gnome Identity Provider.md
> Source: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Rogue%20Gnome%20Identity%20Provider.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `jwt`
**Platform:** Unknown
**Difficulty:** 

## Description

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Concept

1. Introduction 2. Setup 3. Enumeration 4. Exploitation 5. Post-Exploitation/Flag 6. Lessons Learned 7. References

## Objective

Reproduce the documented solution for SANS Holiday Hack Challenge '25 and recover the flag.

## Prerequisites

- Operating System: Kali Tools Used: #curl, #jwt_tool, #CyberChef

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Review Paul's Notes
- Authenticate to the IdP
- Inspect the JWT
- JWKS Spoofing (jku Injection)

## Tools

curl, file, cyberchef

## Phases

### analysis: Review Paul's Notes

Key findings from the notes: Gnome diagnostic interface: http://gnome-48371.atnascorp ATNAS IdP: http://idp.atnascorp/ Paul's CyberChef site: http://paulweb.neighborhood/ Credentials: gnome:SittingOnAShelf The notes also contain pre-built curl commands for the full authentication flow.

```bash
cat ~/notes
```

### analysis: Authenticate to the IdP

The response redirects to the gnome interface with a JWT appended as a token query parameter.

```bash
curl -X POST --data-binary $'username=gnome&password=<REDACTED_SECRET>' http://idp.atnascorp/login
```

### analysis: Inspect the JWT

Pass the token to jwt_tool.py for analysis: The JWT header contains: "alg": "RS256" "jku": "http://idp.atnascorp/.well-known/jwks.json" — the JWKS endpoint the gnome server uses to verify the token signature "kid": "idp-key-2025" The payload contains "admin": false.

```bash
jwt_tool.py
```

### exploitation: JWKS Spoofing (jku Injection)

The jku header tells the verifying server where to fetch the public key for signature validation. If the server follows the jku URL without restricting it to a trusted domain, an attacker can: 1. Generate a new RSA key pair 2. Host the public key at an attacker-controlled URL (Paul's CyberChef site at ~/www/) 3. Modify the JWT payload to set "admin": true 4. Sign the new JWT with the attacker's private key 5. Set jku in the JWT header to point to the attacker-controlled JWKS endpoint Craft the f

```bash
# Place attacker JWKS at:
# http://paulweb.neighborhood/.well-known/jwks.json
```

### exploitation: JWKS Spoofing (jku Injection) (command 2)

The jku header tells the verifying server where to fetch the public key for signature validation. If the server follows the jku URL without restricting it to a trusted domain, an attacker can: 1. Generate a new RSA key pair 2. Host the public key at an attacker-controlled URL (Paul's CyberChef site at ~/www/) 3. Modify the JWT payload to set "admin": true 4. Sign the new JWT with the attacker's private key 5. Set jku in the JWT header to point to the attacker-controlled JWKS endpoint Craft the f

```bash
curl -v http://gnome-48371.atnascorp/auth?token=
```

### analysis: Access the Diagnostic Interface

Extract the session cookie from the auth response, then access the interface:

```bash
curl -H 'Cookie: session=' http://gnome-48371.atnascorp/diagnostic-interface
```

## Lessons Learned

- jku injection is a critical JWT vulnerability: If a JWT verifier fetches the signing key from the URL in the jku header without validating that it belongs to a trusted domain, an attacker can forge arbitrary tokens. Always pin the JWKS URL server-side.
- admin: false in a JWT payload is not access control: JWTs are only as secure as their signature verification. Changing the payload value is trivial — the signature check is the only thing that provides security.
- jwt_tool.py for JWT analysis and attacks: This tool automates JWT inspection, signature algorithm confusion attacks, jku injection, kid injection, and more.
- RS256 doesn't mean secure: RS256 is asymmetric and strong — but the key fetch mechanism (jku) can undermine it entirely if not implemented correctly.

## Source

- Repository: `JoeLipinski/CTF-Writeups`
- Path: `markdown/SANS Holiday Hack Challenge '25/Rogue Gnome Identity Provider.md`
- Commit: `5252d88d73c4d69499573bae113eeee6ccca2699`
- URL: https://github.com/JoeLipinski/CTF-Writeups/blob/5252d88d73c4d69499573bae113eeee6ccca2699/markdown/SANS%20Holiday%20Hack%20Challenge%20'25/Rogue%20Gnome%20Identity%20Provider.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
