# Web and DNS OSINT - Google Dorking

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C1B468FFE8C50613`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#google-dorking
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `social_media_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Google Image TBS (To Be Searched) parameters:

## Concept

Apply the documented Google Dorking technique when a challenge shows the same pattern.

## Objective

Apply the documented Google Dorking technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed.

## Indicators

- Google Image TBS (To Be Searched) parameters:
- Google Dorking

## Phases

### analysis: Recognize Google Dorking

Google Image TBS (To Be Searched) parameters:

### exploitation: Google Dorking

Apply the documented google dorking technique with challenge-specific parameters and inspect the result.

**Expected:** site:example.com filetype:pdf
intitle:"index of" password
inurl:admin
"confidential" filetype:doc

### analysis: Google Dorking (implementation 2)

Apply the documented google dorking technique with challenge-specific parameters and inspect the result.

**Expected:** https://www.google.com/search?q="orange"+"alternant"+site:linkedin.com&tbm=isch&tbs=itp:face

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#google-dorking

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
