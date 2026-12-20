# CTFd Platform Navigation (No Browser) - Detect CTFd

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-099DE052A6BA4AA8`
> Repository: ljagiello/ctf-skills
> Original path: ctf-misc/ctfd-navigation.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/ctfd-navigation.md#detect-ctfd
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

CTFd fingerprints in HTTP responses:

## Concept

Apply the documented Detect CTFd technique when a challenge shows the same pattern.

## Objective

Apply the documented Detect CTFd technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- CTFd fingerprints in HTTP responses:
- Detect CTFd

## Tools

curl

## Phases

### analysis: Recognize Detect CTFd

CTFd fingerprints in HTTP responses:

### exploitation: Detect CTFd

Apply the documented detect ctfd technique with challenge-specific parameters and inspect the result.

```bash
# Check for CTFd signatures in response headers and body
curl -sI "$CTF_URL" | grep -i 'ctfd\|powered-by'

# Check for CTFd API endpoint (returns Swagger UI or JSON)
curl -s "$CTF_URL/api/v1/" | head -20

# Check for CTFd static assets
curl -s "$CTF_URL" | grep -oE '(ctfd|CTFd|/themes/core)'

# Check for CTFd login page structure
curl -s "$CTF_URL/login" | grep -oE 'name="nonce"'
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-misc/ctfd-navigation.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-misc/ctfd-navigation.md#detect-ctfd

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
