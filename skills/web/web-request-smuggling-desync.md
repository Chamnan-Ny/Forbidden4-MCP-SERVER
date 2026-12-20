---
id: web-request-smuggling-desync
name: HTTP request smuggling and parser differential chains
description: "Test front-end/back-end parser differentials across HTTP/1.1 and HTTP/2, CL/TE variants, header normalization, and cache or queue poisoning."
category: web
triggers: ["request smuggling", "desync", "cl.te", "te.cl", "h2c", "http/2 downgrade", "cache poisoning", "response queue", "transfer-encoding", "content-length"]
tools: ["python3"]
optional_tools: ["python3", "curl", "burp", "turbo_intruder"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 89
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-imported-html-123e73]
references: [skill:web-category-overview, skill:challenge-imported-html-123e73]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/DsokeyyV/web-vuln-skills"
source_license: "MIT"
---
# HTTP request smuggling and parser differential chains

Use against authorized targets where a proxy/CDN/load balancer sits in front of
an origin with ambiguous HTTP framing.

## Workflow

1. **Map topology**: front-end server/CDN, HTTP versions supported
   (HTTP/1.1, h2/h2c), connection reuse behavior, and cache behavior.
2. **Probe differentials safely**: timing-based tests with non-destructive
   requests; compare `Content-Length` vs `Transfer-Encoding` precedence,
   obfuscated headers (`Transfer-Encoding: chunked` variants, whitespace,
   duplicate headers, line folding), CRLF injection in URL/header values, and
   path normalization.
3. **Choose primitive**: CL.TE, TE.CL, TE.TE, H2.CL/H2.TE downgrade, response
   desync/queue poisoning, request tunnelling, or CRLF header injection.
4. **Prove impact** on a controlled endpoint: poison only your own request or
   cache key in lab-safe manner; capture the second response/body evidence.
   Prefer proving internal request reachability/header influence over harming
   other users.
5. **Chain**: poisoned response -> credentialed request -> stored XSS/cache
   poisoning -> admin action, or desync -> internal endpoint access -> credential
   leak. Keep request sequences minimal and reproducible.
6. **If timing-only**, repeat under stable connection/keep-alive conditions and
   use raw sockets/HTTP2 multiplexing; do not conflate server errors with
   smuggling.

## Evidence

Save exact raw requests (with secrets redacted), timing deltas, and response
pairing showing the smuggled request prefix/suffix.

## Research basis

- Source lead: https://github.com/DsokeyyV/web-vuln-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Scope check

```python
import shutil

target = "{target}"
optional = ["python3", "curl", "burp", "turbo_intruder"]
print("target:", target)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
