---
id: web-nosql-mongodb-operator-injection
name: NoSQL operator injection and MongoDB query confusion
description: "Test JSON and form APIs for NoSQL operator injection, type confusion, authentication bypass, and blind regex/timing exfiltration on an authorized target."
category: web
triggers: ['nosql injection', 'mongodb operator injection', 'mongo injection', '$ne bypass', '$regex oracle', 'nosql auth bypass', 'json operator injection']
tools: ["python3", "curl"]
optional_tools: ["python3", "curl", "burp", "ffuf"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-nosql-ldap]
references: [skill:web-category-overview, skill:gap-web-nosql-ldap]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://www.mongodb.com/docs/manual/reference/operator/query/"
source_license: "Reference-documentation"
---
# NoSQL operator injection and MongoDB query confusion

Use against an authorized API or lab instance backed by a document database.

## Workflow

1. **Map input parsing.** Identify JSON bodies, nested objects, form fields, cookies, and query parameters that reach a database filter. Compare how the server handles strings versus objects and arrays.
2. **Probe operator injection.** Send test credentials with `{"$ne": null}`, `{"$gt": ""}`, `{"$regex": "^a"}`, `{"$in": [...]}`, and nested `$where` only on the authorized test account. Compare baseline versus injected responses and status codes without dumping data.
3. **Check type confusion.** Test JSON arrays where scalars are expected, duplicate keys, `$where`/`$expr` allow-listing gaps, and URL-encoded bracket notation (`user[$ne]=x`) when qs parsing is enabled.
4. **Blind extraction.** If direct reflection is absent, use bounded Boolean/regex or timing probes to confirm a single character difference; cap requests and never enumerate unrelated users.
5. **Evidence.** Record request bodies, parsed-query behavior, response diff, and the precise operator or type coercion. Recommend schema validation, `$` key rejection, and parameterized queries.

## Guardrails

Do not dump databases or test accounts you do not own. Use deterministic markers and bounded probes.

## Research basis

- Primary reference: https://www.mongodb.com/docs/manual/reference/operator/query/
- Testing guide: https://owasp.org/www-project-web-security-testing-guide/latest/4-Web_Application_Security_Testing/07-Input_Validation_Testing/05.6-Testing_for_NoSQL_Injection
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html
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
