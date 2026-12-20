---
id: web-postmessage-origin-confusion
name: postMessage origin confusion and cross-origin DOM sinks
description: "Audit window.postMessage handlers, targetOrigin wildcard use, and message-to-DOM sinks; validate a controlled cross-origin proof in the browser."
category: web
triggers: ['postmessage', 'postmessage origin bypass', 'targetorigin wildcard', 'message event listener', 'cross-origin dom xss', 'iframe communication']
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
depends_on: [web-category-overview, web-client-side-csp-xsleak-browser-chain]
references: [skill:web-category-overview, skill:web-client-side-csp-xsleak-browser-chain]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage"
source_license: "Reference-documentation"
---
# postMessage origin confusion and cross-origin DOM sinks

Use against an authorized web app that embeds iframes or exchanges window messages.

## Workflow

1. **Inventory listeners.** Search bundles and inline scripts for `addEventListener("message")`, `onmessage`, `postMessage`, iframe sandbox attributes, and `window.opener` usage.
2. **Inspect validation.** Check whether `event.origin` is compared to an exact allow-listed origin, whether `event.source` is checked, and whether payload fields flow into `innerHTML`, `eval`, `location`, script URLs, or postMessage relays.
3. **Test with a controlled origin.** Host a local harness on a different port/origin that sends structured messages. Try benign marker payloads, type confusion (string vs object vs array), and duplicate event delivery. Do not use an untrusted third-party origin.
4. **Check outbound messages.** Intercept `postMessage` calls to see targetOrigin `*` or overly broad origins and whether secrets leak to embedded frames.
5. **Evidence.** Record page URL, listener snippet, sent message, origin/source shown by the handler, DOM diff, and a minimal safe proof.

## Guardrails

Use only pages you control and a local test origin. Do not embed or attack third-party sites.

## Research basis

- Primary reference: https://developer.mozilla.org/en-US/docs/Web/API/Window/postMessage
- Standard: https://html.spec.whatwg.org/multipage/web-messaging.html
- OWASP guidance: https://cheatsheetseries.owasp.org/cheatsheets/HTML5_Security_Cheat_Sheet.html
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
