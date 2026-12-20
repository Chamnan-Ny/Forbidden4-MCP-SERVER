---
id: gap-misc-windows-privesc
name: Windows privilege escalation
description: Enumerate privileges, services, and credentials on an authorized Windows host.
category: misc
triggers: [windows privesc, whoami, privileges, services]
tools: [nxc, impacket-wmiexec]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 83
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-walkthrough-e2859c]
references: [skill:misc-category-overview, skill:challenge-walkthrough-e2859c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Windows privesc

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS` and an authorized host.

## Steps

### 1. Enumerate privileges and services

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
nxc smb "{target}" -u "$AD_USER" -p "$AD_PASS" -x 'whoami /priv & whoami /groups & sc query state= all' 2>&1 | tail -100
```

## Expected

SeImpersonate/SeDebug/Unquoted Service Path or a credential path.
