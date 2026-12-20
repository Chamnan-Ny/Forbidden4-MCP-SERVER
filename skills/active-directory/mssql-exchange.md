---
id: gap-active-directory-mssql-exchange
name: MSSQL and Exchange
description: Enumerate MSSQL/Exchange services and test authenticated access.
category: active-directory
triggers: [mssql, exchange, database, owa]
tools: [impacket-mssqlclient, nxc, curl]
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
# MSSQL / Exchange

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS`.

## Steps

### 1. MSSQL access

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
impacket-mssqlclient "$AD_USER:$AD_PASS@$AD_DOMAIN@{target}" -windows-auth 2>&1 | head -40
```

### 2. Exchange surface

```bash
curl -sS -k --max-time 10 "https://{target}/owa/" 2>/dev/null | head -c 2000
nxc smb "{target}" -u "$AD_USER" -p "$AD_PASS" 2>&1 | tail -20
```

## Expected

Database access, Exchange metadata, or credentials leading to the flag.
