---
id: gap-osint-email-breach
name: Email and breach OSINT
description: Harvest public email/domain intelligence and check breach references.
category: osint
triggers: [email, breach, domain osint, theharvester]
tools: [theHarvester, curl]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [osint-category-overview, challenge-data-breach-421994]
references: [skill:osint-category-overview, skill:challenge-data-breach-421994]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Email / breach

## Steps

### 1. Harvest the domain

```bash
theHarvester -d "{target}" -b all -l 200 -f "{workspace}/harvester" 2>&1 | tail -100
grep -aE '@|flag\{' "{workspace}/harvester"* 2>/dev/null | head -60 || true
```

### 2. Check public references

```bash
curl -sS --max-time 10 "https://web.archive.org/cdx/search/cdx?url={target}*&output=json&limit=50" | head -c 4000
```

## Expected

Email addresses, employee names, leaked URLs, or the flag.
