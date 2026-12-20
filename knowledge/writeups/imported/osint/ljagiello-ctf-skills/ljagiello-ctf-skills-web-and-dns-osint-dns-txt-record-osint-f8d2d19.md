# Web and DNS OSINT - DNS TXT Record OSINT

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-3A126BEF870DFFE5`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/web-and-dns.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#dns-txt-record-osint
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `domain_investigation`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Lesson: DNS TXT records are publicly queryable. Always check TXT, CNAME, MX for CTF domains and subdomains.

## Concept

Apply the documented DNS TXT Record OSINT technique when a challenge shows the same pattern.

## Objective

Apply the documented DNS TXT Record OSINT technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Lesson: DNS TXT records are publicly queryable. Always check TXT, CNAME, MX for CTF domains and subdomains.
- DNS TXT Record OSINT

## Tools

dig

## Phases

### analysis: Recognize DNS TXT Record OSINT

Lesson: DNS TXT records are publicly queryable. Always check TXT, CNAME, MX for CTF domains and subdomains.

### exploitation: DNS TXT Record OSINT

Apply the documented dns txt record osint technique with challenge-specific parameters and inspect the result.

```bash
dig TXT ctf.domain.org
dig TXT _dmarc.domain.org
dig +short -t cname domain.org
dig +short -t mx domain.org
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/web-and-dns.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/web-and-dns.md#dns-txt-record-osint

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
