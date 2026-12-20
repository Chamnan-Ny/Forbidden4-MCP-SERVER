---
id: web-http-parameter-pollution-verb-tamper
name: HTTP parameter pollution and verb/method tampering
description: "Test duplicate and nested parameters plus method-override headers for authorization inconsistency and parser differentials on an authorized target."
category: web
triggers: ['http parameter pollution', 'hpp', 'verb tampering', 'method override', 'x-http-method-override', 'duplicate parameter', 'parameter parser differential']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, web-api-graphql-grpc-bola-logic]
references: [skill:web-category-overview, skill:web-api-graphql-grpc-bola-logic]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/04-Testing_for_HTTP_Parameter_Pollution"
source_license: "Reference-documentation"
---
# HTTP parameter pollution and verb/method tampering

Use against an authorized endpoint where proxy, framework, and handler parse requests differently.

## Workflow

1. **Fingerprint parsers.** Send duplicated query/body parameters, bracket arrays, JSON duplicate keys, and semicolon separators. Record which value reaches the handler by using unique markers and response reflection.
2. **Map authorization checks.** Compare the parameter value used by WAF/auth middleware versus the handler; look for duplicate keys, case variants, `__proto__` keys, and comma-separated filters.
3. **Test method handling.** Try `HEAD`, `OPTIONS`, `TRACE`, `PATCH`, `PUT`, and override headers (`X-HTTP-Method-Override`, `_method`) against endpoints with method-based access checks, recording status and side effects with safe markers.
4. **Test path/parameter normalization.** Combine path traversal, trailing slash, encoded separators, and method overrides to detect inconsistencies between routing and authorization.
5. **Evidence.** Record raw request, parser interpretation, status/body diff, and the exact inconsistency. Recommend a single canonical parser and explicit method allow-lists.

## Guardrails

Only test endpoints in scope; avoid state-changing methods on shared data without lab isolation.

## Research basis

- Primary reference: https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/04-Testing_for_HTTP_Parameter_Pollution
- HTTP semantics: https://www.rfc-editor.org/rfc/rfc9110
- OWASP API Security: https://owasp.org/API-Security/editions/2023/en/0x11-t10/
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
