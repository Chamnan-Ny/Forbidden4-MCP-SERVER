---
id: gap-active-directory-ldap-enum
name: LDAP enumeration
description: Enumerate users, groups, computers, and sensitive attributes over LDAP.
category: active-directory
triggers: [ldap, enumeration, directory, bloodhound]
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
# LDAP enumeration

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS`.

## Steps

### 1. Enumerate the directory

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
BASE="DC=$(echo "$AD_DOMAIN" | sed 's/\./,DC=/g')"
ldapsearch -x -H "ldap://{target}" -D "$AD_USER@$AD_DOMAIN" -w "$AD_PASS" \
  -b "$BASE" "(objectClass=user)" sAMAccountName memberOf 2>/dev/null | head -120
```

## Expected

Usernames, groups, SPNs, or sensitive attributes.
