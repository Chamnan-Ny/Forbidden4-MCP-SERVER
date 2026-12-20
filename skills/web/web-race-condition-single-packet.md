---
id: web-race-condition-single-packet
name: Race conditions and TOCTOU exploitation
description: "Find and exploit check-then-use races, limit overruns, balance/product races, and queue drift using aligned requests and single-packet techniques."
category: web
triggers: ["race condition", "toctou", "race window", "double spend", "limit overrun", "last-byte sync", "single packet", "parallel request"]
tools: ["python3"]
optional_tools: ["python3", "curl", "burp", "turbo_intruder"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, gap-web-smuggling-race]
references: [skill:web-category-overview, skill:gap-web-smuggling-race]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/DsokeyyV/web-vuln-skills"
source_license: "MIT"
---
# Race conditions and TOCTOU exploitation

Use when an application checks state (quota, balance, coupon use, ownership,
MFA/link validity, queue state) in one request and acts in another.

## Workflow

1. **Locate check-then-use boundaries**: coupons/refunds/withdrawals, uploads,
   password reset/OTP verification, invite acceptance, session switching,
   unlink/link, rate-limit counters, cache writes, and state transitions.
2. **Estimate window**: measure sequential timing and side effects; identify
   idempotency keys or database transactions that might close the window.
3. **Synchronize**: prepare requests to the last byte, use multiple parallel
   connections, HTTP/2 multiplexing (if supported) or single-packet burst tools
   to reduce jitter; vary burst size and retry deterministically.
4. **Observe invariants**: count successful side effects or state after the
   burst. A valid race proves the state invariant was violated, not merely
   that requests errored.
5. **Chain**: double-spend -> payout/balance, limit overrun -> brute-force/flag,
   race on verification -> bypass; record the minimal winning burst and the
   resulting state.
6. **Fallback**: if the endpoint is sequential or transactional, look for
   queue/worker drift, TOCTOU filesystem operations, symlink or temp-file
   races, or multi-stage state confusion.

## Guardrails

Use only authorized targets; avoid destructive mass requests and clean up
reversible state changes.

## Research basis

- Source lead: https://github.com/DsokeyyV/web-vuln-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Scope check

```python
import shutil

target = "{target}"
optional = ["python3", "curl", "burp", "turbo_intruder"]
print("target:", target)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
