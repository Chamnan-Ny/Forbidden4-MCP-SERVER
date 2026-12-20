---
id: gap-osint-breach-check
name: Breach and credential exposure
description: Check public breach references and leaked credential indexes for an email/domain.
category: osint
triggers: [breach, leak, credentials, email]
tools: [theHarvester, curl]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 81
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
# Breach check

## Steps

### 1. Harvest domain references

```bash
theHarvester -d "{target}" -b all -l 200 -f "{workspace}/breach" 2>&1 | tail -80
grep -aE '@|password|flag\{' "{workspace}/breach"* 2>/dev/null | head -40 || true
```

### 2. Query public archive indexes

```bash
curl -sS --max-time 15 "https://web.archive.org/cdx/search/cdx?url={target}*&output=json&limit=50" | head -c 3000
```

## Expected

Leaked emails, credentials, or a flag-bearing archived page.
