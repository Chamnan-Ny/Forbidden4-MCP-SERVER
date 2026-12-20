---
id: gap-osint-username-enum
name: Username enumeration
description: Check common public profiles for a username and collect linked identities.
category: osint
triggers: [username, social media, profile, enumeration]
tools: [python3, curl]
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
# Username enumeration

## Steps

### 1. Check common profiles

```python
import urllib.request

name = "{target}".strip().lstrip("@")
sites = [
    "https://github.com/{}",
    "https://gitlab.com/{}",
    "https://bsky.app/profile/{}.bsky.social",
    "https://t.me/{}",
    "https://www.instagram.com/{}/",
]
for template in sites:
    url = template.format(name)
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=8) as response:
            print(response.status, url)
    except Exception as exc:
        print("miss", url, type(exc).__name__)
```

### 2. Search the username

```bash
curl -sS --max-time 10 "https://api.github.com/users/{target}" | head -c 2000
```

## Expected

Existing profiles and public metadata that pivot to the flag.
