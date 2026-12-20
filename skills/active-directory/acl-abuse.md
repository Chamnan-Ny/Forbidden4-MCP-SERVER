---
id: gap-active-directory-acl-abuse
name: AD ACL and BloodHound collection
description: Collect AD relationships and identify ACL paths to privileged objects.
category: active-directory
triggers: [acl, bloodhound, genericall, writedacl, forcechangepassword]
tools: [bloodhound-python]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 86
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
# AD ACL abuse

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS` and DNS/DC reachability.

## Steps

### 1. Collect BloodHound data

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
bloodhound-python -u "$AD_USER" -p "$AD_PASS" -d "$AD_DOMAIN" \
  -ns "{target}" -c All --zip -o "{workspace}/bloodhound" 2>&1 | tail -80
```

### 2. List collected files

```bash
find "{workspace}/bloodhound" -type f -maxdepth 2 -printf '%f %s bytes\n' 2>/dev/null | head -30
```

## Expected

BloodHound JSON/ZIP data showing ACL edges such as GenericAll, WriteDACL,
ForceChangePassword, or DCSync.
