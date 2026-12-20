# CTF Web - Auth & Access Control Attacks - IDOR on Unauthenticated WIP Endpoints (srdnlenCTF 2026)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F91936D1759E4E94`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/auth-and-access.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access.md#idor-on-unauthenticated-wip-endpoints-srdnlenctf-2026
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `idor`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(MSN Revive): An IDOR (Insecure Direct Object Reference) vulnerability — a "work-in-progress" endpoint (/api/export/chat) is missing both @login_required decorator and resource ownership checks (is_member). Any user (or unauthenticated request) can access any resource by providing its ID.

## Concept

Apply the documented IDOR on Unauthenticated WIP Endpoints (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Objective

Apply the documented IDOR on Unauthenticated WIP Endpoints (srdnlenCTF 2026) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- (MSN Revive): An IDOR (Insecure Direct Object Reference) vulnerability — a "work-in-progress" endpoint (/api/export/chat) is missing both @login_required decorator and resource own
- IDOR on Unauthenticated WIP Endpoints (srdnlenCTF 2026)

## Tools

curl

## Phases

### analysis: Recognize IDOR on Unauthenticated WIP Endpoints (srdnlenCTF 2026)

(MSN Revive): An IDOR (Insecure Direct Object Reference) vulnerability — a "work-in-progress" endpoint (/api/export/chat) is missing both @login_required decorator and resource ownership checks (is_member). Any user (or unauthenticated request) can access any resource by providing its ID.

### exploitation: IDOR on Unauthenticated WIP Endpoints (srdnlenCTF 2026)

Apply the documented idor on unauthenticated wip endpoints (srdnlenctf 2026) technique with challenge-specific parameters and inspect the result.

```bash
# Target endpoint missing auth + ownership check
curl -X POST http://target/api/export/chat \
  -H 'Content-Type: application/json' \
  -d '{"session_id":"00000000-0000-0000-0000-000000000000"}'
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/auth-and-access.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/auth-and-access.md#idor-on-unauthenticated-wip-endpoints-srdnlenctf-2026

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
