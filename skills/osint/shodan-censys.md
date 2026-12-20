---
id: gap-osint-shodan-censys
name: Shodan and Censys pivots
description: Query exposure search engines for hosts, certificates, and services.
category: osint
triggers: [shodan, censys, exposure, certificate]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 81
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
# Shodan / Censys

## Steps

### 1. Query public endpoints

```bash
curl -sS --max-time 15 "https://crt.sh/?q=%25.{target}&output=json" 2>/dev/null | head -c 4000
curl -sS --max-time 15 "https://internetdb.shodan.io/{target}" 2>/dev/null | head -c 3000
```

## Expected

Open ports, certificates, hostnames, or a flag-bearing service.
