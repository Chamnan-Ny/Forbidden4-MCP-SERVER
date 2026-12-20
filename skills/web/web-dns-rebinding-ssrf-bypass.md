---
id: web-dns-rebinding-ssrf-bypass
name: DNS rebinding, redirect, and parser tricks for SSRF bypass
description: "Test SSRF allow-list and network-filter bypasses with DNS rebinding, redirect chains, IP encodings, and alternate schemes on an authorized target."
category: web
triggers: ['dns rebinding', 'ssrf bypass', 'ssrf allowlist bypass', 'redirect ssrf', 'ip encoding bypass', 'metadata ssrf']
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
depends_on: [web-category-overview, web-ssrf-cloud-metadata-chain]
references: [skill:web-category-overview, skill:web-ssrf-cloud-metadata-chain]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://owasp.org/www-community/attacks/Server_Side_Request_Forgery"
source_license: "Reference-documentation"
---
# DNS rebinding, redirect, and parser tricks for SSRF bypass

Use against an authorized app that fetches attacker-supplied URLs or hosts.

## Workflow

1. **Map the fetcher.** Observe scheme restrictions, host allow/deny lists, redirect following, response reflection, timeout differences, and DNS resolution timing. Record whether only HTTP/2 or specific headers are accepted.
2. **Test resolver/parser differentials.** Use authorized local test domains and encodings: decimal/octal/hex IPv4, IPv6 mapped forms, userinfo urls, trailing dots, mixed case, Unicode dots, and redirect chains ending at an allow-listed host or internal lab endpoint.
3. **Test DNS rebinding.** With your own rebindable domain pointing first to a public lab address and then to a loopback/lab address, verify whether the server re-resolves between validation and request. Keep TTL and retries controlled.
4. **Validate target scope.** Use a local callback listener to prove inbound requests; if the lab provides a metadata simulator, request only the documented path and a small marker.
5. **Evidence.** Record URL, resolver answer sequence, callback logs, response diff, and which control (allow-list, IP pinning, redirect filtering, DNS pinning) failed.

## Guardrails

Never target cloud metadata or internal production services outside your authorized lab. Do not use public rebinding services against third parties.

## Research basis

- Primary reference: https://owasp.org/www-community/attacks/Server_Side_Request_Forgery
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html
- DNS reference: https://www.rfc-editor.org/rfc/rfc1034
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
