---
id: gap-active-directory-sid-history
name: SID history abuse
description: Inspect SID history and trust keys for cross-domain privilege paths.
category: active-directory
triggers: [sid history, sid filtering, trust key, extra sid]
tools: [ldapsearch, impacket-secretsdump, bloodhound-python]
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
# SID history

Requires domain credentials and a DC at `{target}`.

## Steps

### 1. Query accounts with SID history

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
BASE="DC=$(echo "$AD_DOMAIN" | sed 's/\./,DC=/g')"
ldapsearch -x -H "ldap://{target}" -D "$AD_USER@$AD_DOMAIN" -w "$AD_PASS" -b "$BASE" \
  "(sIDHistory=*)" sAMAccountName sIDHistory 2>/dev/null | head -80
```

## Expected

An account carrying a privileged SID from another domain.
