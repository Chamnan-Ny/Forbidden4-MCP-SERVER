# Geolocation and Media Analysis - IP Geolocation and Attribution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-78AC5317A242BEE3`
> Repository: ljagiello/ctf-skills
> Original path: ctf-osint/geolocation-and-media.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#ip-geolocation-and-attribution
> License: MIT
> Validation: unverified
> Verification: imported
> Category: osint

**Category:** `osint`
**Subcategory:** `image_osint`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Free geolocation services: Bangladesh IP ranges (common in KCTF): 103.150.x.x - Bangladesh ISPs Mobile prefixes: +880 13/14/15/16/17/18/19

## Concept

Apply the documented IP Geolocation and Attribution technique when a challenge shows the same pattern.

## Objective

Apply the documented IP Geolocation and Attribution technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Free geolocation services: Bangladesh IP ranges (common in KCTF): 103.150.x.x - Bangladesh ISPs Mobile prefixes: +880 13/14/15/16/17/18/19
- IP Geolocation and Attribution

## Tools

curl

## Phases

### analysis: Recognize IP Geolocation and Attribution

Free geolocation services: Bangladesh IP ranges (common in KCTF): 103.150.x.x - Bangladesh ISPs Mobile prefixes: +880 13/14/15/16/17/18/19

### exploitation: IP Geolocation and Attribution

Apply the documented ip geolocation and attribution technique with challenge-specific parameters and inspect the result.

```bash
# IP-API (no key required)
curl "http://ip-api.com/json/{target_ip}"

# ipinfo.io
curl "https://ipinfo.io/{target_ip}/json"
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-osint/geolocation-and-media.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-osint/geolocation-and-media.md#ip-geolocation-and-attribution

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
