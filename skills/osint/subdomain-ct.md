---
id: gap-osint-subdomain-ct
name: Subdomain and certificate transparency
description: Enumerate subdomains from certificate transparency and historical DNS.
category: osint
triggers: [subdomain, certificate transparency, crt.sh, dns]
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
# Subdomain / CT

## Steps

### 1. Query certificate transparency

```bash
curl -sS --max-time 15 "https://crt.sh/?q=%25.{target}&output=json" \
  | grep -aoE '"name_value":"[^"]+' | head -80
```

### 2. Resolve candidates

```bash
for host in $(curl -sS --max-time 15 "https://crt.sh/?q=%25.{target}&output=json" \
  | grep -aoE '"name_value":"[^"]+' | cut -d'"' -f4 | tr '\n' ' '); do
  getent ahostsv4 "$host" >/dev/null 2>&1 && echo "$host"
done | sort -u | head -60
```

## Expected

New subdomains, internal hostnames, or a flag-bearing service.
