---
id: gap-osint-wayback
name: Wayback and certificate history
description: Query the Wayback CDX API and certificate transparency for removed pages and subdomains.
category: osint
triggers: [wayback, archive.org, certificate transparency, subdomain]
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
depends_on: [osint-category-overview, challenge-gus-52e00e]
references: [skill:osint-category-overview, skill:challenge-gus-52e00e]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Wayback / certificate history

## Steps

### 1. Query Wayback

```bash
curl -sS --max-time 15 "https://web.archive.org/cdx/search/cdx?url={target}*&output=json&limit=100&collapse=urlkey" \
  | head -c 6000
```

### 2. Query certificate transparency

```bash
curl -sS --max-time 15 "https://crt.sh/?q=%25.{target}&output=json" | head -c 6000
```

## Expected

Removed URLs, old parameters, subdomains, or a flag in an archived response.
