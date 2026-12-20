---
id: web-and-dns-osint-dns-txt-record-osint
name: Web and DNS OSINT - DNS TXT Record OSINT
description: Lesson: DNS TXT records are publicly queryable. Always check TXT, CNAME, MX for CTF domains and subdomains.
category: osint
triggers: [dns txt record osint, domain_investigation, osint, web, dns, txt, record]
tools: [dig]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: ljagiello-ctf-skills-web-and-dns-osint-dns-txt-record-osint-f8d2d19
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Web and DNS OSINT - DNS TXT Record OSINT

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `ljagiello-ctf-skills-web-and-dns-osint-dns-txt-record-osint-f8d2d19.json` (`TECH-3A126BEF870DFFE5`)
**Source validation:** `imported`

## When to use

- DNS TXT Record OSINT
- domain_investigation
- osint

## Steps

### 1. Recognize DNS TXT Record OSINT

Lesson: DNS TXT records are publicly queryable. Always check TXT, CNAME, MX for CTF domains and subdomains.

### 2. DNS TXT Record OSINT

Apply the documented dns txt record osint technique with challenge-specific parameters and inspect the result.

```bash
dig TXT ctf.domain.org
dig TXT _dmarc.domain.org
dig +short -t cname domain.org
dig +short -t mx domain.org
```

## Placeholders to review

`TXT`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
