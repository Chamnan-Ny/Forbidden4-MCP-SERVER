# CTF Web - OAuth, SAML & Infrastructure Auth Attacks - Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-DD32E07F8441DC47`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-infra.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#base64-decode-leniency-and-parameter-override-for-signature-bypass-bctf-2016
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Server RSA-signs an order string, then parses &-separated parameters. Python's b64decode() silently ignores non-base64 characters. Appending &price=0 after the base64 signature exploits both behaviors:

## Concept

Apply the documented Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016) technique when a challenge shows the same pattern.

## Objective

Apply the documented Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Server RSA-signs an order string, then parses &-separated parameters. Python's b64decode() silently ignores non-base64 characters. Appending &price=0 after the base64 signature exp
- Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)

## Tools

python

## Phases

### analysis: Recognize Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)

Server RSA-signs an order string, then parses &-separated parameters. Python's b64decode() silently ignores non-base64 characters. Appending &price=0 after the base64 signature exploits both behaviors:

### exploitation: Base64 Decode Leniency and Parameter Override for Signature Bypass (BCTF 2016)

Apply the documented base64 decode leniency and parameter override for signature bypass (bctf 2016) technique with challenge-specific parameters and inspect the result.

```python
# Original signed order: "item=widget&price=100"
# Server returns: base64(RSA_sign(order)) as signature

# Attack: append &price=0 after the signature
# b64decode("VALID_SIG_BASE64&price=0") silently ignores "&price=0"
# But the parameter parser sees: item=widget&price=100&price=0
# Last value wins: price=0
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-infra.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-infra.md#base64-decode-leniency-and-parameter-override-for-signature-bypass-bctf-2016

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
