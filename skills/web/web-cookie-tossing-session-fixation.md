---
id: web-cookie-tossing-session-fixation
name: Cookie tossing, session fixation, and logout invalidation flaws
description: "Audit session cookie scope, duplicate-cookie precedence, fixation, rotation, and logout invalidation on an authorized application."
category: web
triggers: ['cookie tossing', 'session fixation', 'session cookie scope', 'logout invalidation', 'cookie path domain', 'duplicate cookie', 'session rotation']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 85
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, web-password-reset-mfa-bypass]
references: [skill:web-category-overview, skill:web-password-reset-mfa-bypass]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html"
source_license: "Reference-documentation"
---
# Cookie tossing, session fixation, and logout invalidation flaws

Use against an authorized application in a lab.

## Workflow

1. **Map cookie attributes.** Login with a test account and record `Path`, `Domain`, `Expires`, `HttpOnly`, `Secure`, `SameSite`, cookie name prefixes (`__Host-`, `__Secure-`), and whether multiple cookies with the same name exist.
2. **Test fixation and rotation.** Set a known session identifier before login, complete login, and check whether the session value rotates. Repeat after password reset, role change, and re-authentication.
3. **Test cookie tossing.** From a controlled sibling/subdomain or path (only if in scope), send a second cookie with the same name and observe server precedence. Check whether logout deletes only one path and leaves another valid.
4. **Check authorization state.** Compare server-side session storage vs client-side signed/unsigned cookies, idle/absolute timeout, and replay after logout or account disable.
5. **Evidence.** Record raw Set-Cookie/Cookie headers, two-browser session state, request replay result, and remediation guidance (rotation, exact path/domain, `__Host-` prefix, server-side revocation).

## Guardrails

Use only lab subdomains and test accounts you are authorized to control.

## Research basis

- Primary reference: https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
- Cookie standard: https://www.rfc-editor.org/rfc/rfc6265
- OWASP WSTG: https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/06-Session_Management_Testing/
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
