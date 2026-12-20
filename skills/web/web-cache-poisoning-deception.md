---
id: web-cache-poisoning-deception
name: Web cache poisoning and cache deception chains
description: "Identify unkeyed inputs and cache-key transformations, prove cache poisoning or deception on an authorized target, and test path confusion, header reflection, and cache normalization."
category: web
triggers: ["web cache poisoning", "cache poisoning", "cache deception", "web cache deception", "unkeyed header", "unkeyed input", "cache key", "x-cache", "cache buster", "cache key injection"]
tools: ["python3"]
optional_tools: ["python3", "curl", "burp", "param-miner"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 91
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-host-header-cache]
references: [skill:web-category-overview, skill:gap-web-host-header-cache]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://portswigger.net/web-security/web-cache-poisoning"
source_license: "Reference-documentation"
---
# Web cache poisoning and cache deception chains

Use against an authorized target behind a CDN, reverse proxy, or framework cache.

## Workflow

1. **Establish cache behavior.** Compare responses with and without a random cache-buster parameter, look for `X-Cache`, `CF-Cache-Status`, `Age`, `Via`, `Cache-Control`, `Vary`, and 304 behavior. Map which routes are cacheable and whether unkeyed cookies/headers/query params/methods affect the body.
2. **Find unkeyed inputs.** Test header reflection and routing headers (`X-Forwarded-Host`, `X-Forwarded-Scheme`, `X-Forwarded-For`, `X-Host`, `Forwarded`, `Origin`, `Referer`, `X-Original-URL`, `X-Rewrite-URL`) and query/cookie parameters. Use a unique cache-buster for every probe, and confirm a cache hit by replaying the request without the buster.
3. **Exploit cache-key flaws.** Check excluded query parameters, excluded ports, normalized paths/encodings, dot-segment resolution, duplicate parameters, unkeyed method/body, and `Vary` mistakes. Chain reflected XSS, script import hijack, redirect, or HTML injection into a cached response; only poison your own cache key first.
4. **Test deception.** Append static-looking suffixes (`;x=.css`, `%2f`, encoded dot segments, `/static/`) to authenticated/profile or API URLs and check whether the cache stores personalized responses. Confirm with a second clean client while authenticated as a controlled lab user.
5. **Evidence and cleanup.** Record raw requests, cache headers, cache-buster/replay proof, hit/miss timeline, and the exact query key. Purge or wait out the poisoned entry only in the authorized lab.

## Guardrails

Never poison a production cache key used by real users. Use a unique cache-buster or lab target and clearly prove impact with a controlled marker.

## Research basis

- Primary reference: https://portswigger.net/web-security/web-cache-poisoning
- Secondary reference: https://cheatsheetseries.owasp.org/cheatsheets/Web_Cache_Security_Cheat_Sheet.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc, parsed.path)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl"]})
print("probe_headers:", ["X-Forwarded-Host", "X-Forwarded-Scheme", "X-Forwarded-For", "X-Original-URL", "Forwarded", "Origin"])
print("observe_headers:", ["X-Cache", "CF-Cache-Status", "Age", "Via", "Vary", "Cache-Control"])
```
