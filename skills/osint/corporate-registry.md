---
id: gap-osint-corporate-registry
name: Corporate registry OSINT
description: Search corporate registries for officers, addresses, and linked companies.
category: osint
triggers: [corporate registry, company, opencorporates, officer]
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
depends_on: [osint-category-overview, challenge-operation-not-found-osint-1014-solves-50-points-815946]
references: [skill:osint-category-overview, skill:challenge-operation-not-found-osint-1014-solves-50-points-815946]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Corporate registry

## Steps

### 1. Query public registry data

```bash
curl -sS --max-time 15 "https://api.opencorporates.com/v0.4/companies/search?q={target}" \
  | head -c 5000
```

### 2. Search linked officers

```bash
curl -sS --max-time 15 "https://api.opencorporates.com/v0.4/officers/search?q={target}" \
  | head -c 5000
```

## Expected

Company records, officers, addresses, or a linked identity/flag.
