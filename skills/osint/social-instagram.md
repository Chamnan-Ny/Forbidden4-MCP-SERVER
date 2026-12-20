---
id: gap-osint-social-instagram
name: Instagram/X profile pivots
description: Check public Instagram/X profiles and metadata for a username.
category: osint
triggers: [instagram, twitter, x.com, social]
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
# Instagram / X

## Steps

### 1. Check public profiles

```bash
for url in "https://www.instagram.com/{target}/" "https://x.com/{target}" "https://nitter.net/{target}"; do
  echo "== $url"
  curl -sS -L --max-time 10 "$url" 2>/dev/null | grep -aiE 'og:title|og:description|flag\{' | head -6
done
```

## Expected

A public profile, linked identity, or flag in metadata.
