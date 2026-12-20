---
id: gap-active-directory-adfs-entra-connect
name: ADFS and Entra Connect
description: Enumerate ADFS/Entra Connect endpoints and credential material.
category: active-directory
triggers: [adfs, entra connect, azure ad connect, sso]
tools: [curl, ldapsearch, strings]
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
# ADFS / Entra Connect

## Steps

### 1. ADFS metadata

```bash
curl -sS -k --max-time 10 "https://{target}/adfs/ls/" 2>/dev/null | head -c 2000
curl -sS -k --max-time 10 "https://{target}/adfs/services/trust/mex" 2>/dev/null | head -c 2000
```

### 2. Entra Connect configuration

```bash
ldapsearch -x -H "ldap://{target}" -b "CN=Microsoft Azure AD Connect,CN=Program Data,DC=..." 2>/dev/null | head -60
```

## Expected

Federation endpoints or stored connector credentials.
