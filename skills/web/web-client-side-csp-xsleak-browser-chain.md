---
id: web-client-side-csp-xsleak-browser-chain
name: Client-side chains: XSS, CSP, DOM clobbering, and XS-Leaks
description: "Exploit browser-context bugs from XSS/session takeover through CSP bypass, DOM clobbering, postMessage, service workers, and XS-Leak/WebRTC side channels."
category: web
triggers: ["xss", "csp bypass", "dom clobbering", "postmessage", "service worker", "xs-leak", "cors", "webrtc", "account takeover", "browser bot"]
tools: ["python3"]
optional_tools: ["python3", "node", "playwright"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 86
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-dom-clobbering]
references: [skill:web-category-overview, skill:gap-web-dom-clobbering]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Client-side chains: XSS, CSP, DOM clobbering, and XS-Leaks

Use when the path to the flag runs through a browser, admin bot, or
client-side session rather than server data alone.

## Workflow

1. **Map client surface**: input sources/sinks (HTML/attribute/URL/JS/DOM),
   sanitizers/templating, CSP/Trusted Types, cookie SameSite/Domain/Path,
   postMessage listeners, service workers, iframes, and bot behaviors.
2. **Get execution**: test context-appropriate payloads, mutation XSS, DOM
   clobbering, dangling markup, script gadgets in allowed CDNs, JSONP/import
   maps, and open redirect-to-XSS chains; verify execution with a controlled
   observable (callback/navigation) rather than alert noise.
3. **Bypass CSP**: identify allowed script origins/base-uri, nonce/hash reuse,
   strict-dynamic gadgets, `unsafe-eval`/JSONP/angular gadgets, and meta-tag
   injection if possible.
4. **Escalate browser state**: steal non-HttpOnly session data or CSRF-token
   via same-origin API, use service worker persistence, postMessage to opener,
   or abuse OAuth popup; chain to admin action/flag read.
5. **XS-Leak/cross-origin side channels**: frame counting, error/status oracle,
   CORB/CORP/COOP/COEP, cache probing, timing; confirm with repeated
   measurements and a baseline.
6. **Browser bot**: respect target origin/scope, avoid destructive payloads,
   and preserve evidence of the exfiltrated response.

## Guardrails

Only target the challenge's authorized bot/origin. Do not steal real user
sessions; use test data and capture proof.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Scope check

```python
import shutil

target = "{target}"
optional = ["python3", "node", "playwright"]
print("target:", target)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
