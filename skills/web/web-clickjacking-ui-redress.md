---
id: web-clickjacking-ui-redress
name: Clickjacking and UI redress proof-of-concept
description: "Determine whether sensitive actions can be framed, test frame-busting bypasses, and build bounded clickjacking or multi-step UI-redress proofs on an authorized target."
category: web
triggers: ["clickjacking", "ui redress", "ui redressing", "frame busting", "framebusting", "x-frame-options", "frame-ancestors", "iframe overlay", "clickbandit"]
tools: ["python3"]
optional_tools: ["python3", "curl", "burp", "playwright"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-400-ineedmonies-5c484f]
references: [skill:web-category-overview, skill:challenge-400-ineedmonies-5c484f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://portswigger.net/web-security/clickjacking"
source_license: "Reference-documentation"
---
# Clickjacking and UI redress proof-of-concept

Use on an authorized web target when a state-changing action or account control may be framed.

## Workflow

1. **Check framing protections.** Inspect `Content-Security-Policy: frame-ancestors`, `X-Frame-Options`, cookie `SameSite`, and any client-side frame-busting script. Test in a browser, not only with curl, because some protections are DOM-based.
2. **Select a sensitive action.** Identify a click-reachable action (delete/change email/transfer/authorize/role change/API key reveal) and any hidden form fields or CSRF tokens. Clickjacking bypasses CSRF tokens because the request occurs on-domain inside the iframe.
3. **Build a minimal overlay.** Frame the target with opacity near zero or layered decoy buttons, use `z-index`, absolute positioning, pointer-events, and scroll offsets to line up the action. For GET/prefilled forms test URL parameters; for multi-step flows use staged clicks or pointer-events tricks.
4. **Test weak frame-busting.** Try `sandbox="allow-forms allow-scripts allow-same-origin"`, double framing, `onbeforeunload` dismissal, or framing a page whose top-navigation check is bypassable. Confirm via browser console whether the frame stays loaded.
5. **Prove impact.** Use a controlled lab account and a harmless marker action; capture the attacker HTML, iframe state, and resulting server request/response. Report missing headers and remediation (`frame-ancestors 'none'` or `X-Frame-Options: DENY`, plus SameSite cookies).

## Guardrails

Only demonstrate on authorized lab accounts. Do not target real users or perform destructive actions.

## Research basis

- Primary reference: https://portswigger.net/web-security/clickjacking
- Secondary reference: https://portswigger.net/kb/issues/005009a0_frameable-response-potential-clickjacking
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "playwright"]})
print("headers_to_check:", ["Content-Security-Policy: frame-ancestors", "X-Frame-Options", "Set-Cookie: SameSite"])
print("proof_steps: frame target -> align hidden action -> controlled click -> capture server effect")
```
