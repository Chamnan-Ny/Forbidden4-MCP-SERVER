---
id: gap-active-directory-gpo-trust
name: GPO and trust abuse
description: Enumerate GPO permissions and domain trust relationships for privilege escalation.
category: active-directory
triggers: [gpo, group policy, trust, sid history, forest]
tools: [bloodhound-python, ldapsearch]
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
optional_tools: [impacket]
---
# GPO / trust

Requires domain credentials and a DC at `{target}`.

## Steps

### 1. Collect domain relationships

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
bloodhound-python -u "$AD_USER" -p "$AD_PASS" -d "$AD_DOMAIN" -ns "{target}" -c All --zip -o "{workspace}/bh" 2>&1 | tail -20
```

### 2. Inspect trusts and GPO links

```bash
ldapsearch -x -H "ldap://{target}" -D "$AD_USER@$AD_DOMAIN" -w "$AD_PASS" \
  -b "DC=$(echo "$AD_DOMAIN" | sed 's/\./,DC=/g')" \
  "(objectClass=trustedDomain)" 2>/dev/null | head -80
```

## Expected

A writable GPO, trust key, or SID-history path to a privileged group.
