# CTF Web - Advanced Client-Side Attacks - CSP Bypass via Attacker-Controlled Mime Type for Same-Origin Scripts (Midnight Sun CTF Finals 2018)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3ED9BB3FC3907031`
> Repository: ljagiello/ctf-skills
> Original path: ctf-web/client-side-advanced.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side-advanced.md#csp-bypass-via-attacker-controlled-mime-type-for-same-origin-scripts-midnight-sun-ctf-finals-2018
> License: MIT
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `xss`
**Platform:** CTF Skills
**Difficulty:** 

## Description

(Mimisbrunnr): Endpoint /xss?xss=&mimis= echoes payload with an attacker-chosen Content-Type. CSP is script-src 'self' and X-Content-Type-Options: nosniff is set, so normal XSS injection is blocked. But by choosing mimis=application/javascript (or Chrome's permissive jscript), the same-origin response becomes loadable as a script via .

## Concept

Apply the documented CSP Bypass via Attacker-Controlled Mime Type for Same-Origin Scripts (Midnight Sun CTF Finals 2018) technique when a challenge shows the same pattern.

## Objective

Apply the documented CSP Bypass via Attacker-Controlled Mime Type for Same-Origin Scripts (Midnight Sun CTF Finals 2018) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- (Mimisbrunnr): Endpoint /xss?xss=&mimis= echoes payload with an attacker-chosen Content-Type. CSP is script-src 'self' and X-Content-Type-Options: nosniff is set, so normal XSS inj
- CSP Bypass via Attacker-Controlled Mime Type for Same-Origin Scripts (Midnight Sun CTF Finals 2018)

## Phases

### analysis: Recognize CSP Bypass via Attacker-Controlled Mime Type for Same-Origin Scripts (Midnight Sun CTF Finals 2018)

(Mimisbrunnr): Endpoint /xss?xss=&mimis= echoes payload with an attacker-chosen Content-Type. CSP is script-src 'self' and X-Content-Type-Options: nosniff is set, so normal XSS injection is blocked. But by choosing mimis=application/javascript (or Chrome's permissive jscript), the same-origin response becomes loadable as a script via .

### exploitation: CSP Bypass via Attacker-Controlled Mime Type for Same-Origin Scripts (Midnight Sun CTF Finals 2018)

Apply the documented csp bypass via attacker-controlled mime type for same-origin scripts (midnight sun ctf finals 2018) technique with challenge-specific parameters and inspect the result.

Documented artifact:

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-web/client-side-advanced.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-web/client-side-advanced.md#csp-bypass-via-attacker-controlled-mime-type-for-same-origin-scripts-midnight-sun-ctf-finals-2018

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
