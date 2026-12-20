---
id: misc-multistage-pivot-sessions
name: Session acquisition, persistence, and multi-protocol pivots
description: "Acquire and preserve authenticated sessions, tokens, cookies, TOTP seeds, shells, and footholds so later stages can test post-auth or lateral surfaces without re-login."
category: misc
triggers: ["post-auth", "session artifact", "authenticated session", "pivot", "foothold", "storageState", "ssh pivot", "lateral movement", "token replay"]
tools: ["python3"]
optional_tools: ["python3", "curl", "playwright", "ssh", "socat"]
artifacts: []
requires: []
auto: true
trusted: true
priority: 92
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-walkthrough-e2859c]
references: [skill:misc-category-overview, skill:challenge-walkthrough-e2859c]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/transilienceai/communitytools"
source_license: "MIT"
---
# Session acquisition, persistence, and pivots

Use for authorized multi-stage challenges where later work depends on an
authenticated browser/API session, a shell, a database connection, or a
foothold on another host. Separate **session acquisition** from **auth attacks**.

## Workflow

1. **Scope and secrets**: confirm target, allowed accounts, and reversible
   writes. Load test credentials from the environment; never paste cookies,
   seeds, or tokens into reports, findings, or prompts.
2. **Acquire a session** using `http_session_start` / `http_request` for HTTP,
   `browser_automation` when JavaScript or storage state is required, or the
   provided service session tools for TCP/TLS. Save reusable artifacts such as
   Playwright storage state or a raw bearer token in the workspace and record a
   reference with `record_intermediate_secret`.
3. **Verify before handing off**: make one minimal authenticated request and
   assert an authorized response (not 401/403/login redirect). Record expiry and
   refresh strategy. If MFA/OTP is required, use the provided test account or
   TOTP seed; do not brute-force MFA here.
4. **Map pivots**: authenticated endpoint -> upload/injection -> shell ->
   local files -> credentials -> second service -> flag. Keep each hop as a
   separate state record with its own proof.
5. **Persist live sessions** with the stateful tools instead of reconnecting
   for every step. If a session expires, refresh rather than replaying stale
   tokens; if a shell is one-shot, stage a durable callback or file transfer
   within authorized scope.
6. **Clean up** reversible artifacts and record evidence.

## Artifact contract

```text
session_id: <tool session id>
auth_type: cookie | bearer | basic | ssh | custom
proof: GET /me -> 200 {"user":"..."} (never store secret value)
expires_at: ...
usable_for: [endpoint, upload, admin, pivot]
```

If authentication cannot be obtained, report the exact missing prerequisite
instead of treating the post-auth surface as tested.

## Research basis

- Source lead: https://github.com/transilienceai/communitytools (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Skill readiness check

```python
import shutil

optional = ["python3", "curl", "playwright", "ssh", "socat"]
print("stage_workflow_ready:", __import__("hashlib").sha256(b"misc-multistage-pivot-sessions").hexdigest()[:12])
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
