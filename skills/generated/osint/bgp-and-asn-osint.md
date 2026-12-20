---
id: bgp-and-asn-osint
name: BGP and ASN OSINT
description: ASN/prefix mapping, route history, hijacks, and infrastructure attribution.
category: osint
triggers: [bgp, asn, prefix hijack, rpki, osint]
tools: [whois]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: imported
source_playbook: gap-bgp-and-asn-osint
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [RIPEstat, BGPStream]
---
# BGP and ASN OSINT

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-bgp-and-asn-osint.json` (`TECH-2EEDEE58D886FBD4`)
**Source validation:** `imported`

## When to use

- BGP
- ASN
- prefix hijack
- RPKI

## Steps

### 1. Map ASN/prefix

Resolve IP to ASN/prefix and identify the owning organization.

```bash
whois -h whois.cymru.com ' -v 8.8.8.8'
```

**Expected:** ASN/prefix/org.

### 2. Check route history

Use RIPEstat/BGPStream for announcements, withdrawals, and origin changes.

**Expected:** A route timeline.

### 3. Detect hijack/leak

Compare expected vs observed origin and MOAS; check RPKI validity.

**Expected:** A hijack/leak candidate.

### 4. Corroborate

Cross-check with traceroute and threat intel.

**Expected:** An attributed network event.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
