---
id: gap-osint-social-graph
name: Social graph and transport tracking
description: Build a social/transport graph from public profiles and travel posts.
category: osint
triggers: [social graph, transport, flight, travel]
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
# Social graph / transport

## Steps

### 1. Search public references

```bash
for q in "{target}" "{target} flight" "{target} instagram" "{target} telegram"; do
  echo "== $q"
  curl -sS --max-time 10 -G --data-urlencode "q=$q" "https://html.duckduckgo.com/html/" 2>/dev/null | grep -aoE 'result__a[^>]*>[^<]+' | head -5
done
```

## Expected

Linked accounts, locations, or a flag-bearing post.
