---
id: web-ssti-engine-fingerprint-rce
name: Server-side template injection fingerprinting and sandbox escape
description: "Identify template context, fingerprint engines with arithmetic probes, and validate controlled SSTI impact in an authorized lab."
category: web
triggers: ['ssti', 'server-side template injection', 'template injection', 'jinja2 sandbox escape', 'twig ssti', 'freemarker template', 'template fingerprint']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 92
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, web-sqli-lfi-upload-deser-rce]
references: [skill:web-category-overview, skill:web-sqli-lfi-upload-deser-rce]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://portswigger.net/web-security/server-side-template-injection"
source_license: "Reference-documentation"
---
# Server-side template injection fingerprinting and sandbox escape

Use against an authorized application that renders user input in templates.

## Workflow

1. **Find template context.** Probe reflection points in HTML body, attributes, error pages, email templates, PDF generators, and API responses with benign expressions (`7*7`, `{{7*7}}`, `${7*7}`, `<%= 7*7 %>`).
2. **Fingerprint the engine.** Distinguish Jinja/Twig, Freemarker, Velocity, Smarty, Handlebars, and ERB using harmless engine-specific expression variants. Note escaping and autoescape behavior.
3. **Test sandbox boundaries.** On a local lab instance, map available objects/filters and check for documented sandbox escapes. Prefer reading a controlled marker file or rendering a fixed string; avoid shell commands unless the challenge explicitly expects RCE.
4. **Blind/timing confirmation.** If output is indirect, use bounded arithmetic or timing probes and compare baseline latency; keep payloads short.
5. **Evidence.** Record input, rendered response diff, engine identity, sandbox behavior, and remediation guidance (logic-less templates, context-aware escaping, sandboxing).

## Guardrails

Only run escape payloads on authorized lab targets. Never test destructive commands on shared services.

## Research basis

- Primary reference: https://portswigger.net/web-security/server-side-template-injection
- Testing guide: https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/18-Testing_for_Server-side_Template_Injection
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/Injection_Prevention_Cheat_Sheet.html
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
