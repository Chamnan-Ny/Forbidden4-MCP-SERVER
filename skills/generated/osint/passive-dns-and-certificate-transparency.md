---
id: passive-dns-and-certificate-transparency
name: Passive DNS and certificate transparency
description: Historical DNS, CT logs, subdomain discovery, and infrastructure clustering.
category: osint
triggers: [passive dns, certificate transparency, subdomain, passive, dns, certificate, transparency]
tools: [dig]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 50
network: true
validation: imported
source_playbook: gap-passive-dns-and-certificate-transparency
source_type: technique
version: 1.0.0
level: technique
depends_on: [osint-category-overview]
references: [skill:osint-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [crt.sh, SecurityTrails, Netlas]
---
# Passive DNS and certificate transparency

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `gap-passive-dns-and-certificate-transparency.json` (`TECH-09B7CADF3607CF21`)
**Source validation:** `imported`

## When to use

- passive DNS
- certificate transparency
- subdomain

## Steps

### 1. Query current records

Resolve A/AAAA/MX/TXT/NS and WHOIS/RDAP.

```bash
dig +short example.com ANY
whois example.com
```

**Expected:** Current profile.

### 2. Pull history/CT

Use passive DNS and crt.sh for historical IPs and certificate SANs.

```bash
curl 'https://crt.sh/?q=%25.example.com&output=json'
```

**Expected:** Historical/CT hostnames.

### 3. Cluster infrastructure

Reverse-pivot IPs/hostnames, ASN, and name servers.

**Expected:** A domain/IP cluster.

### 4. Corroborate

Cross-check current DNS and hosting; avoid CDN false attribution.

**Expected:** A defensible map.

## Placeholders to review

`ANY`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
