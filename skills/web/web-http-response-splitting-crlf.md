---
id: web-http-response-splitting-crlf
name: HTTP response splitting, CRLF injection, and header poisoning
description: "Test encoded CR/LF injection in headers, parameters, redirects, and cached responses; confirm with a controlled marker and avoid real-user impact."
category: web
triggers: ['crlf injection', 'response splitting', 'header injection', 'http header injection', 'redirect header', 'newline injection', 'cache poisoning header']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 90
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, web-request-smuggling-desync]
references: [skill:web-category-overview, skill:web-request-smuggling-desync]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://owasp.org/www-community/attacks/HTTP_Response_Splitting"
source_license: "Reference-documentation"
---
# HTTP response splitting, CRLF injection, and header poisoning

Use against an authorized lab target that reflects input into headers or redirects.

## Workflow

1. **Locate header sinks.** Identify parameters, cookies, path segments, and headers reflected in `Location`, `Set-Cookie`, `Content-Type`, cache headers, or custom response headers. Note proxy behavior (CDN, reverse proxy, app server).
2. **Probe injection encodings.** Test `%0d%0a`, `%0a`, raw CR/LF where allowed, double encoding, overlong UTF-8, and Unicode line separators. Use a harmless marker header such as `X-Probe: 1` rather than injecting active content.
3. **Confirm splitting.** Check whether injected bytes create a new header, split the response body, alter cache keys, or create a scriptable response. Test with and without a proxy because normalization differs.
4. **Chain safely.** If a cache is involved, poison only a unique cache-buster key. If reflection reaches HTML/JS, prove with a non-executing marker first, then a controlled lab payload.
5. **Evidence and remediation.** Record raw bytes sent/received, proxy status, injected header, and cache or browser effect. Recommend strict header encoding and allow-list validation.

## Guardrails

Never inject real users' cached entries or send destructive CRLF payloads to production.

## Research basis

- Primary reference: https://owasp.org/www-community/attacks/HTTP_Response_Splitting
- Protocol reference: https://www.rfc-editor.org/rfc/rfc9112
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc, parsed.path)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl"]})
print("scope_check:", "authorized target only; use lab accounts and controlled callbacks")
```
