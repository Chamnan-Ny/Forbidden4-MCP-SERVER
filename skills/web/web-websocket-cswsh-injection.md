---
id: web-websocket-cswsh-injection
name: WebSocket CSWSH, handshake, and message injection
description: "Assess WebSocket handshakes for cross-site hijacking and test frame/message injection, origin trust, session binding, and upgrade-header manipulation."
category: web
triggers: ["websocket", "cswsh", "cross-site websocket", "websocket hijacking", "sec-websocket", "ws handshake", "socket.io", "graphql subscriptions"]
tools: ["python3"]
optional_tools: ["python3", "websocat", "curl", "burp", "playwright"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 90
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-crlf-0d-0a-injection-795e8b]
references: [skill:web-category-overview, skill:challenge-crlf-0d-0a-injection-795e8b]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_type: documentation
source_url: "https://portswigger.net/web-security/websockets"
source_license: "Reference-documentation"
---
# WebSocket CSWSH, handshake, and message injection

Use on an authorized target that exposes a WebSocket endpoint.

## Workflow

1. **Capture the upgrade.** Find the HTTP/1.1 `Upgrade: websocket` handshake (or socket.io/GraphQL subscription URL), cookies, origin, `Sec-WebSocket-Key`, subprotocol, and any application headers. Record the full handshake and prove the connection with `websocat` or a small Python client.
2. **Map the frame protocol.** Send/replay frames; classify JSON/MessagePack/text/binary, subscribe/command/action fields, sequence numbers, IDs, and server-pushed events. Exercise bindings for SQLi, NoSQLi, template/command injection, SSRF, authorization checks, and stored XSS on both directions.
3. **Test session and handshake trust.** Compare authenticated vs unauthenticated sockets, forged `Origin` values, `X-Forwarded-For`/`Host`/`X-Forwarded-Host` changes, missing CSRF tokens, and whether authorization is rechecked per frame rather than only at handshake. A standalone client can set any `Origin`; a browser cross-origin test is required to prove CSWSH.
4. **Prove CSWSH safely.** From a page on a different origin, open the socket with the victim's ambient cookies, send the expected subscribe/READY command, read data, and exfiltrate only a controlled marker to a callback or lab sink. Verify on a test account and keep the payload minimal.
5. **Evidence.** Save the raw handshake, exact frames, origin/cookie behavior, and the cross-origin proof including the attacker page and callback. Note if cookie `SameSite` or an explicit Origin allowlist on the server blocks the attack.

## Guardrails

Only test accounts/endpoints in scope. Do not exfiltrate real user chat or credentials; stop at a controlled marker proving access.

## Research basis

- Primary reference: https://portswigger.net/web-security/websockets and https://portswigger.net/web-security/websockets/cross-site-websocket-hijacking
- Secondary reference: https://owasp.org/www-project-web-security-testing-guide/ (WSTG WebSockets)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "ws://" + target)
scheme = "wss" if parsed.scheme in {"https", "wss"} else "ws"
print("target_host:", parsed.hostname, "port:", parsed.port, "ws_scheme:", scheme)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "websocat", "curl"]})
print("checks: upgrade headers, Origin policy, cookie session, per-frame authz, frame injection")
```
