# Inside Man

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CEE68C52698D32A5`
> Repository: Gems52/deadface-ctf-2026-writeups
> Original path: writeups/mobile/inside-man.md
> Source: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/mobile/inside-man.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** 

## Description

This challenge reuses the exact same APK and the exact same background story as Diagnosis: De Monne Financial suspects DEADFACE either compromised a developer account, or found something hardcoded in the app that gave them easy access. Where "Diagnosis" was solved purely through static analysis of the app file, "Inside Man" required actually using one of the secrets found to talk to the real backend server.

## Concept

This challenge reuses the exact same APK and the exact same background story as Diagnosis: De Monne Financial suspects DEADFACE either compromised a developer account, or found something hardcoded in the app that gave them easy access. Where "Diagnosis" was solved purely through static analysis of the app file, "Inside Man" required actually using one of the secrets found to talk to the real backend server.

## Objective

Reproduce the documented solution for Inside Man and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- 1. Reuse the backdoor account discovered earlier
- 2. Call the real login endpoint
- 3. Read the flag directly from the server's response
- Flag

## Tools

curl, file

## Phases

### recon: 1. Reuse the backdoor account discovered earlier

During the "Diagnosis" challenge, a hardcoded backdoor account baked into the app's login screen was already found: The idea for this challenge was to actually log in as this account against the app's real backend API, to prove that this backdoor genuinely grants unauthorized access, exactly how DEADFACE would have used it.

**Expected:** email:    audit@demonne-financial.local
password: <REDACTED_SECRET>

### analysis: 2. Call the real login endpoint

By reading the app's networking code, the base API address the app talks to (http://dmf.dctf.io:8081/) was already identified, along with the exact login endpoint used by the mobile app (/api/auth/login). The exact request the app itself would send was replicated using curl:

```bash
curl -s -i -X POST \
  -H "Content-Type: application/json" \
  -d '{"email":"audit@demonne-financial.local","password":"demonnefinancial"}' \
  http://dmf.dctf.io:8081/api/auth/login
```

### flag_recovery: 3. Read the flag directly from the server's response

The server replied with HTTP/1.1 200 OK, confirming the backdoor account is active and accepted, along with a normal login session token (a JWT) and a small JSON object describing the logged-in user. That user object contained an extra field that is clearly not meant to be there in a real production system: The server itself hands back the flag directly inside the message field the moment this backdoor account logs in, proof that this leftover "audit" account is exactly the undocumented door DEA

Documented artifact:
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "email": "audit@demonne-financial.local",
    "id": 5,
    "message": "<REDACTED_FLAG>",
    "name": "Audit System"
  }
}

### flag_recovery: Flag

← Back to index

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `Gems52/deadface-ctf-2026-writeups`
- Path: `writeups/mobile/inside-man.md`
- Commit: `ea9f891a7b86244656e60ddbad81cf3c8d8fe231`
- URL: https://github.com/Gems52/deadface-ctf-2026-writeups/blob/ea9f891a7b86244656e60ddbad81cf3c8d8fe231/writeups/mobile/inside-man.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
