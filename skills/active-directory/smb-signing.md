---
id: gap-active-directory-smb-signing
name: SMB signing and relay
description: Check SMB signing and identify relay targets in an authorized lab.
category: active-directory
triggers: [smb signing, relay, ntlm, smb]
tools: [nxc, impacket-ntlmrelayx, smbclient]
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
# SMB signing / relay

Authorized lab only.

## Steps

### 1. Check signing

```bash
: "${AD_DOMAIN:?set AD_DOMAIN}" "${AD_USER:?set AD_USER}" "${AD_PASS:?set AD_PASS}"
nxc smb "{target}" -u "$AD_USER" -p "$AD_PASS" --gen-relay-list "{workspace}/relay.txt" 2>&1 | tail -60
cat "{workspace}/relay.txt" 2>/dev/null | head -20
```

### 2. Inspect relay targets

```bash
smbclient -L "//{target}" -N 2>&1 | head -30
```

## Expected

Hosts with signing disabled, suitable for an authorized NTLM relay.
