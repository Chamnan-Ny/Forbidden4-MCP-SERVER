---
id: web-business-logic-state-machine-mapping
name: Web business-logic state-machine mapping
description: "Model web/API workflows as states and transitions to find authz gaps, price/quantity tampering, workflow skips, replay, and inconsistent invariants."
category: web
triggers: ["business logic", "state machine", "workflow bypass", "price manipulation", "coupon", "race", "invariant", "multi-step", "e-commerce", "order workflow"]
tools: ["python3"]
optional_tools: ["python3", "curl", "burp"]
artifacts: []
requires: ["target"]
auto: true
trusted: true
priority: 88
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [web-category-overview, challenge-authentication-bypass-via-flawed-state-machine-e6fbdf]
references: [skill:web-category-overview, skill:challenge-authentication-bypass-via-flawed-state-machine-e6fbdf]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/SnailSploit/Claude-Red"
source_license: "MIT"
---
# Web business-logic state-machine mapping

Use for multi-step web flows where the bug is an invalid transition, missing
server-side invariant, or identity/price/quantity mismatch rather than a classic
injection.

## Workflow

1. **Model states/actors**: steps (cart/quote/order/payment/refund/transfer/
   invite/reset), state fields, owner/role, and allowed transitions. Capture
   requests for each transition using two test accounts.
2. **Mutate the contract**: skip steps, replay completed steps, interleave two
   flows/accounts, alter hidden fields (price, quantity, status, role, user ID,
   currency, coupon), submit client-calculated totals, or call later-step
   endpoints early/late.
3. **Check server-side invariants**: ownership/authorization per state,
   one-time token/coupon/idempotency key, balance/quantity conservation,
   negative/decimal/overflow values, cross-tenant object references, and
   whether UI-only restrictions are enforced server-side.
4. **Race/concurrency**: combine with parallel requests/single-packet attack
   for limit overruns, double-spend, multi-use OTP/coupon, or double refund;
   verify persistent state after burst.
5. **Prove impact** with a clean state transition and resulting unauthorized
   value/state/flag. Record request sequence and server responses.

## Guardrails

Use only authorized test accounts; avoid destructive changes to shared data;
restore reversible state where possible.

## Research basis

- Source lead: https://github.com/SnailSploit/Claude-Red (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Scope check

```python
import shutil

target = "{target}"
optional = ["python3", "curl", "burp"]
print("target:", target)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
