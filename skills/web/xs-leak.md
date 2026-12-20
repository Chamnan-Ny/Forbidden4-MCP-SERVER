---
id: gap-web-xs-leak
name: XS-Leak, COOP/COEP, WebRTC
description: Inspect cross-site leak headers and browser-side IP/state exposure.
category: web
triggers: [xs leak, coop, coep, webrtc]
tools: [curl, python3]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 80
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [web-category-overview, challenge-reset-forgotten-password-bypass-fd5104]
references: [skill:web-category-overview, skill:challenge-reset-forgotten-password-bypass-fd5104]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# XS-Leak / COOP / WebRTC

## Steps

### 1. Inspect isolation headers

```bash
curl -sS -D - --max-time 10 "{target}" -o /dev/null 2>/dev/null \
  | grep -aiE 'cross-origin-opener|cross-origin-embedder|cross-origin-resource'
```

### 2. Test WebRTC candidate exposure

```bash
# In a browser challenge, evaluate RTCPeerConnection with a STUN server and
# inspect ICE candidates for internal IPs.
echo "Use browser_automation with RTCPeerConnection for WebRTC leaks."
```

## Expected

Missing COOP/COEP enabling XS-Leaks, or ICE candidates leaking an internal IP.
