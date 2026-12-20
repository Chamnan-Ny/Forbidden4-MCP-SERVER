---
id: gap-osint-social-telegram
name: Social and Telegram OSINT
description: Check public Telegram/social profiles and linked metadata for a username.
category: osint
triggers: [telegram, social media, profile, username]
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
depends_on: [osint-category-overview, challenge-cache-me-outside-8dd8c9]
references: [skill:osint-category-overview, skill:challenge-cache-me-outside-8dd8c9]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Social / Telegram

## Steps

### 1. Check public profile pages

```bash
for url in "https://t.me/{target}" "https://github.com/{target}" "https://bsky.app/profile/{target}.bsky.social"; do
  echo "== $url"
  curl -sS --max-time 10 -L "$url" 2>/dev/null | grep -aiE 'og:title|og:description|flag\{' | head -5
done
```

## Expected

A public profile, linked identity, or flag in profile metadata.
