---
id: gap-active-directory-forest-trust
name: Forest and domain trust abuse
description: Enumerate trust direction/transitivity and SID filtering weaknesses.
category: active-directory
triggers: [forest trust, domain trust, sid filtering, trust key]
tools: [bloodhound-python, ldapsearch]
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
optional_tools: [impacket]
---
# Forest / domain trust

Requires domain credentials and a DC at `{target}`.

## Steps

### 1. Enumerate trusts

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
BASE="DC=$(echo "$AD_DOMAIN" | sed 's/\./,DC=/g')"
ldapsearch -x -H "ldap://{target}" -D "$AD_USER@$AD_DOMAIN" -w "$AD_PASS" -b "$BASE" \
  "(objectClass=trustedDomain)" trustDirection trustType trustAttributes cn 2>/dev/null | head -100
```

## Expected

A bidirectional/transitive trust or a SID-filtering weakness.
