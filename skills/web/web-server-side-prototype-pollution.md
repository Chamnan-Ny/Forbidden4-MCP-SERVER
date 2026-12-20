---
id: web-server-side-prototype-pollution
name: Server-side prototype pollution and gadget discovery
description: "Detect recursive merge and query-parser prototype pollution on Node.js/JavaScript services, then validate controlled server-side gadgets without destabilizing the process."
category: web
triggers: ['prototype pollution', 'server-side prototype pollution', '__proto__', 'constructor.prototype', 'javascript merge gadget', 'node query parser pollution']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 87
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-prototype-pollution]
references: [skill:web-category-overview, skill:gap-web-prototype-pollution]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://portswigger.net/web-security/prototype-pollution/server-side"
source_license: "Reference-documentation"
---
# Server-side prototype pollution and gadget discovery

Use against an authorized Node.js/JavaScript service or local lab.

## Workflow

1. **Find object merge sinks.** Map JSON bodies, PATCH endpoints, configuration importers, and query-string parsers that recursively merge user-controlled objects into defaults.
2. **Probe observable effects.** Inject benign non-destructive keys into `__proto__` and `constructor.prototype` (for example `status`, `isAdmin`, `json spaces`, or a unique marker field) and compare response status, headers, serialized JSON indentation, or reflected fields. Avoid crashing keys such as `toString` initially.
3. **Confirm persistence vs per-request.** Determine whether the polluted property affects only the current process or subsequent requests; use a fresh session and clean restart assumptions.
4. **Validate a controlled gadget.** In the lab, test a documented, non-destructive gadget such as overriding a response option or template variable. Never use shell command gadgets against production.
5. **Evidence.** Record the exact merge payload, baseline vs polluted response, process restart behavior, and remediation advice (schema allow-lists, `Object.create(null)`, freezing prototypes).

## Guardrails

Prototype pollution can crash shared services. Use a disposable lab instance and reversible keys.

## Research basis

- Primary reference: https://portswigger.net/web-security/prototype-pollution/server-side
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/Prototype_Pollution_Prevention_Cheat_Sheet.html
- Node security: https://nodejs.org/en/learn/getting-started/security-best-practices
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
