---
id: gap-active-directory-adidns
name: ADIDNS abuse
description: Enumerate and modify AD-integrated DNS records where permissions allow.
category: active-directory
triggers: [adidns, dns, adidnsdump, record]
tools: [ldapsearch, nxc]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [active-directory-category-overview, gap-active-directory-dcsync]
references: [skill:active-directory-category-overview, skill:gap-active-directory-dcsync]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ADIDNS

Requires domain credentials and a DC at `{target}`.

## Steps

### 1. Enumerate DNS records

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
nxc ldap "{target}" -u "$AD_USER" -p "$AD_PASS" -M adidnsdump 2>&1 | tail -60
```

## Expected

Writable DNS records or a record pointing to an attacker-controlled host.
