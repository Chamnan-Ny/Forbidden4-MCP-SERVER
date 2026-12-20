# True CTF Love

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-59DC679176A011D5`
> Repository: ctf-cit/CIT-CTF-2025
> Original path: forensics/true_ctf_love/true_ctf_love.md
> Source: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/forensics/true_ctf_love/true_ctf_love.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CIT CTF 2025
**Difficulty:** 

## Description

Upon opening the challenge .eml file, the flag is hidden in the DKIM-Signature portion of the email header, Base64 encoded to match the actual DKIM-Signature of the email. Once it is Base64 decoded, you get this:

## Concept

Upon opening the challenge .eml file, the flag is hidden in the DKIM-Signature portion of the email header, Base64 encoded to match the actual DKIM-Signature of the email. Once it is Base64 decoded, you get this:

## Objective

Reproduce the documented solution for True CTF Love and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)

## Tools

file

## Phases

### exploitation: Solution

Upon opening the challenge .eml file, the flag is hidden in the DKIM-Signature portion of the email header, Base64 encoded to match the actual DKIM-Signature of the email. Once it is Base64 decoded, you get this:

Documented artifact:
b=V293LCB3aGF0IGEgYmVhdXRpZnVsIGxpdHRsZSBwb2VtLiBJIGFsbW9zdCBzaGVkI
	 GEgdGVhciByZWFkaW5nIHRoYXQuIEhvcGVmdWxseSB5b3UgbGVhcm5lZCBtb3JlIGFi
	 b3V0IGVtYWlsIGhlYWRlcnMuIEJ1dCBzZXJpb3VzbHksIGl0IGdldHMgbWUgd29uZGV
	 yaW5nLi4uIGRvIHlvdSBsb3ZlIENURnMgYXMgbXVjaCBhcyB0aGV5IGRvPwoKQ0lUe2
	 lfbDB2M19jdGYkX3QwMH0=

### exploitation: Solution (command 2)

Upon opening the challenge .eml file, the flag is hidden in the DKIM-Signature portion of the email header, Base64 encoded to match the actual DKIM-Signature of the email. Once it is Base64 decoded, you get this:

Documented artifact:
Wow, what a beautiful little poem. I almost shed a tear reading that. Hopefully you learned more about email headers. But seriously, it gets me wondering... do you love CTFs as much as they do?

<REDACTED_FLAG>

## Source

- Repository: `ctf-cit/CIT-CTF-2025`
- Path: `forensics/true_ctf_love/true_ctf_love.md`
- Commit: `99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f`
- URL: https://github.com/ctf-cit/CIT-CTF-2025/blob/99e9f97fb1d68ed6d1a77abad8be67cb75ca9b3f/forensics/true_ctf_love/true_ctf_love.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
