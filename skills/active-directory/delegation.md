---
id: gap-active-directory-delegation
name: Kerberos delegation abuse
description: Enumerate unconstrained/constrained/resource-based delegation and identify abuse paths.
category: active-directory
triggers: [delegation, unconstrained, constrained, rbcd, kerberos]
tools: [impacket-findDelegation, bloodhound-python]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 85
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
# Delegation

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS`, and a DC at `{target}`.

## Steps

### 1. Enumerate delegation

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
impacket-findDelegation "$AD_DOMAIN/$AD_USER:$AD_PASS" -dc-ip "{target}" 2>&1 | tee "{workspace}/delegation.txt" | head -80
```

### 2. Collect BloodHound paths

```bash
bloodhound-python -u "$AD_USER" -p "$AD_PASS" -d "$AD_DOMAIN" -ns "{target}" -c All --zip -o "{workspace}/bh" 2>&1 | tail -20
```

## Expected

An unconstrained/constrained delegation target or writable `msDS-AllowedToActOnBehalfOfOtherIdentity`.
