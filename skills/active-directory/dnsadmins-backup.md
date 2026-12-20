---
id: gap-active-directory-dnsadmins-backup
name: DNSAdmins and Backup Operators
description: Abuse DNSAdmins DLL loading and backup privileges.
category: active-directory
triggers: [dnsadmins, backup operators, sebackup, dll]
tools: [nxc]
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
optional_tools: [impacket]
---
# DNSAdmins / Backup Operators

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS`.

## Steps

### 1. Enumerate memberships

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
nxc ldap "{target}" -u "$AD_USER" -p "$AD_PASS" -M groupmembers 2>&1 | grep -aiE 'DNSAdmins|Backup Operators' | head -20
```

## Expected

Membership in a group enabling DLL/registry or backup abuse.
