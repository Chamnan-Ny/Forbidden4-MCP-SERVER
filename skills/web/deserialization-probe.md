---
id: gap-web-deserialization-probe
name: Deserialization probe
description: Fingerprint framework and session format to identify PHP, Java, Python, or ViewState deserialization.
category: web
triggers: [deserialization, pickle, php object, java serialized, viewstate]
tools: [curl, grep, strings]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 84
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-modifying-serialized-objects-0a1ec1]
references: [skill:web-category-overview, skill:challenge-modifying-serialized-objects-0a1ec1]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Deserialization probe

## Steps

### 1. Fingerprint framework and cookies

```bash
curl -sS -D "{workspace}/headers.txt" --max-time 10 "{target}" -o "{workspace}/body.html" 2>/dev/null || true
grep -aiE 'php|java|spring|flask|django|express|asp.net|viewstate' \
  "{workspace}/headers.txt" "{workspace}/body.html" 2>/dev/null | head -40
```

### 2. Inspect encoded session values

```bash
grep -aoE '([A-Za-z0-9+/=_-]{40,})' "{workspace}/body.html" 2>/dev/null | head -20
```

## Expected

A framework-specific serialized object, ViewState blob, or session cookie
that can be tested with a matching gadget chain.
