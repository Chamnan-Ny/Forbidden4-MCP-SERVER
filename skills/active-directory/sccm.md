---
id: gap-active-directory-sccm
name: SCCM reconnaissance
description: Enumerate SCCM management points, site codes, and deployment credentials.
category: active-directory
triggers: [sccm, mecm, configuration manager, pxe]
tools: [ldapsearch, bloodhound-python]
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
optional_tools: [sccmhunter]
---
# SCCM

Requires an authorized SCCM lab and domain credentials.

## Steps

### 1. Enumerate SCCM infrastructure

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
sccmhunter find -u "$AD_USER" -p "$AD_PASS" -d "$AD_DOMAIN" -dc-ip "{target}" 2>&1 | tee "{workspace}/sccm.txt" | head -80
```

### 2. Inspect discovered site systems

```bash
grep -aiE 'site code|management point|distribution point|flag\{' "{workspace}/sccm.txt" 2>/dev/null | head -40
```

## Expected

An SCCM site code, management point, or deployment credential path.
