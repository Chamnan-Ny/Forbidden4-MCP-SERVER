---
id: geolocation-and-media-analysis-ip-geolocation-and-attribution
name: Geolocation and Media Analysis - IP Geolocation and Attribution
description: Free geolocation services: Bangladesh IP ranges (common in KCTF): 103.150.x.x - Bangladesh ISPs Mobile prefixes: +880 13/14/15/16/17/18/19
category: osint
triggers: [ip geolocation and attribution, image_osint, osint, geolocation, media, analysis, attribution]
tools: [curl]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: ljagiello-ctf-skills-geolocation-and-media-analysis-ip-geolocation-and-attributi
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Geolocation and Media Analysis - IP Geolocation and Attribution

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-geolocation-and-media-analysis-ip-geolocation-and-attribution-11b3a56.json` (`TECH-78AC5317A242BEE3`)
**Source validation:** `imported`

## When to use

- IP Geolocation and Attribution
- image_osint
- osint

## Steps

### 1. Recognize IP Geolocation and Attribution

Free geolocation services: Bangladesh IP ranges (common in KCTF): 103.150.x.x - Bangladesh ISPs Mobile prefixes: +880 13/14/15/16/17/18/19

### 2. IP Geolocation and Attribution

Apply the documented ip geolocation and attribution technique with challenge-specific parameters and inspect the result.

```bash
# IP-API (no key required)
curl "http://ip-api.com/json/{target_ip}"

# ipinfo.io
curl "https://ipinfo.io/{target_ip}/json"
```

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
