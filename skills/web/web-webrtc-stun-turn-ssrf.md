---
id: web-webrtc-stun-turn-ssrf
name: WebRTC/STUN/TURN SSRF and signaling abuse
description: "Test WebRTC signaling, ICE/STUN/TURN configuration, and TURN relay endpoints for SSRF, credential leakage, arbitrary relay abuse, origin/auth bypass, and media-path pivoting in authorized targets."
category: web
triggers: ["webrtc", "stun", "turn", "ice candidate", "coturn", "sdp", "rtc", "trickle ice"]
tools: ["python3"]
optional_tools: ["python3", "curl", "turnutils_uclient", "nmap", "wireshark"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 89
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
source_url: "https://www.rfc-editor.org/rfc/rfc8656"
source_license: "Reference-documentation"
---
# WebRTC/STUN/TURN SSRF and signaling abuse

Use against authorized WebRTC apps, TURN servers, or lab signaling endpoints.

## Workflow

1. **Map signaling and ICE config.** Inspect `/ice`, WebSocket signaling, SDP offers/answers, and `RTCConfiguration.iceServers`. Extract STUN/TURN URIs, realms, static credentials, ephemeral credential endpoints (REST/time-limited HMAC), TURN transports (UDP/TCP/TLS), and media ports. Determine whether the app accepts arbitrary ICE candidates or relays.
2. **Test SSRF and relay abuse.** Check if the server fetches attacker-supplied ICE/STUN/TURN URLs, webhook URLs, or SDP `c=`/`m=` addresses. Try TURN `Allocate` with controlled credentials to see if the relay permits connections to arbitrary internal IPs/ports (TURN SSRF/tunnelling), and inspect whether unauthenticated or over-broad credential issuance exists.
3. **Test auth and isolation.** Verify TURN long-term credential HMAC, nonce/realm binding, origin checks, TLS enforcement, and whether expired/other-tenant credentials work. Check for TURN `CreatePermission`/`ChannelBind` to metadata/internal services and for leaks in TURN logs or API responses.
4. **Test media/signaling trust.** Look for missing DTLS fingerprint verification, SDP injection, ICE candidate injection, remote track metadata leaks, signaling origin/CSRF flaws, and browser permission bypasses. Use a lab browser/peer and controlled markers only.
5. **Verify impact.** Prove a controlled internal request/callback or unauthorized relay with a unique marker, then report exact config, credentials source, request/response, and exposure. Do not relay real traffic or scan third-party networks.

## Research basis

- Primary reference: https://www.rfc-editor.org/rfc/rfc8656 (TURN) and https://www.rfc-editor.org/rfc/rfc8445 (ICE)
- Secondary reference: https://www.rfc-editor.org/rfc/rfc8829 (WebRTC security considerations)
- Original workflow synthesis; no third-party code or extended text copied.

## Safe target readiness probe

```python
import shutil
from urllib.parse import urlparse

target = "{target}".strip()
parsed = urlparse(target if "://" in target else "http://" + target)
print("target:", parsed.scheme, parsed.netloc)
print("helpers:", {name: bool(shutil.which(name)) for name in ["python3", "curl", "turnutils_uclient", "nmap"]})
print("inspect: iceServers, turn realm/nonce, ephemeral credentials, origin checks, TURN permissions")
```
