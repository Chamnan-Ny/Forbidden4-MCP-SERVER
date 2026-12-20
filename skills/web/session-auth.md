---
id: gap-web-session-auth
name: Session and cookie analysis
description: Decode Flask/Django/PHP session cookies and test unsigned or weak sessions.
category: web
triggers: [session, cookie, flask, django, php]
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
depends_on: [web-category-overview, challenge-sessions-12fa91]
references: [skill:web-category-overview, skill:challenge-sessions-12fa91]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Session / cookie

## Steps

### 1. Inspect cookies

```python
import base64
import json
import urllib.request

target = "{target}"
request = urllib.request.Request(target, headers={"User-Agent": "Mozilla/5.0"})
with urllib.request.urlopen(request, timeout=10) as response:
    for cookie in response.headers.get_all("Set-Cookie") or []:
        print(cookie)
        value = cookie.split(";", 1)[0].split("=", 1)[-1]
        for candidate in (value, value.split(".")[0]):
            try:
                print(base64.urlsafe_b64decode(candidate + "=" * (-len(candidate) % 4))[:2000])
            except Exception:
                pass
```

## Expected

A decodable/unsigned session containing role, user, or flag data.
