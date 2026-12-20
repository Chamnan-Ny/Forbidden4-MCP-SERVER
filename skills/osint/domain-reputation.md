---
id: gap-osint-domain-reputation
name: Domain reputation and passive DNS
description: Correlate passive DNS, certificates, and reputation history for a domain.
category: osint
triggers: [domain reputation, passive dns, certificate, history]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 79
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
# Domain reputation

## Steps

### 1. Query passive DNS/CT

```bash
curl -sS --max-time 15 "https://crt.sh/?q=%25.{target}&output=json" | head -c 4000
curl -sS --max-time 15 "https://api.hackertarget.com/hostsearch/?q={target}" | head -c 2000
```

## Expected

Historical subdomains, certificates, or a flag-bearing host.
