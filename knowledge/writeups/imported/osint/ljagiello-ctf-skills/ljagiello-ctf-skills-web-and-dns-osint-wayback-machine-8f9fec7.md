# Web and DNS OSINT - Wayback Machine

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0461B39AEF7FF613`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#wayback-machine
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Check for deleted posts, old profiles, cached pages CDX API for programmatic access to archive index

## Concept

Apply the documented Wayback Machine technique when a challenge shows the same pattern.

## Objective

Apply the documented Wayback Machine technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Check for deleted posts, old profiles, cached pages CDX API for programmatic access to archive index
- Wayback Machine

## Tools

curl

## Phases

### analysis: Recognize Wayback Machine

Check for deleted posts, old profiles, cached pages CDX API for programmatic access to archive index

### exploitation: Wayback Machine

Apply the documented wayback machine technique with challenge-specific parameters and inspect the result.

```bash
# Find all archived URLs for a site
curl "http://web.archive.org/cdx/search/cdx?url=example.com*&output=json&fl=timestamp,original,statuscode"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#wayback-machine

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
