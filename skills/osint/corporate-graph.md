---
id: gap-osint-corporate-graph
name: Corporate ownership graph
description: Map corporate ownership, officers, and addresses across registries.
category: osint
triggers: [corporate graph, ownership, officer, registry]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 78
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [osint-category-overview, challenge-cache-me-outside-8dd8c9]
references: [skill:osint-category-overview, skill:challenge-cache-me-outside-8dd8c9]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Corporate ownership graph

## Steps

### 1. Query registry data

```bash
curl -sS --max-time 15 "https://api.opencorporates.com/v0.4/companies/search?q={target}" | head -c 5000
curl -sS --max-time 15 "https://api.opencorporates.com/v0.4/officers/search?q={target}" | head -c 5000
```

## Expected

Parent/subsidiary links, officers, addresses, or the flag.
