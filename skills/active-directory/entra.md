---
id: gap-active-directory-entra
name: Entra ID / Azure AD recon
description: Enumerate tenant metadata and common Entra ID configuration endpoints.
category: active-directory
triggers: [entra, azure ad, tenant, openid]
tools: [curl, grep]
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
# Entra ID

## Steps

### 1. Fetch tenant metadata

```bash
for path in ".well-known/openid-configuration" "common/discovery/instance"; do
  echo "== $path"
  curl -sS --max-time 10 "https://login.microsoftonline.com/{target}/$path" 2>/dev/null | head -c 3000
  echo
done
```

## Expected

Tenant ID, endpoints, or federation configuration useful for auth attacks.
