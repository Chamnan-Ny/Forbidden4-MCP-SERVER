---
id: misc-web3-defi-invariant-rule-audit
name: DeFi invariant and rule-based audit checklist
description: "Apply high-signal DeFi audit rules: Uniswap V4 hooks, Solady/permit assumptions, ERC4626/4337, delegatecall/diamond, cross-chain, and fee/rounding invariants."
category: misc
triggers: ["uniswap v4", "hook", "solady", "permit2", "erc4626", "erc4337", "diamond", "eip2535", "cross-chain", "cosmwasm", "defi invariant"]
tools: ["python3"]
optional_tools: ["forge", "slither", "solc", "python3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 85
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-sighunt-f5bacf]
references: [skill:misc-category-overview, skill:challenge-sighunt-f5bacf]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/omermaksutii/RugProof"
source_license: "MIT"
---
# DeFi invariant and rule-based audit checklist

Use for protocol integrations with subtle accounting/assumption bugs, especially
Uniswap V4 hooks, Solady libraries, proxies/diamonds, and cross-chain flows.

## Workflow

1. **List integrations and assumptions**: external protocol versions, hook
   permissions/flags, token quirks (fee-on-transfer, rebasing, non-standard
   returns), permit/ECDSA rules, proxy/diamond storage layouts, cross-chain
   message validation.
2. **Check invariant breakpoints**:
   - Uniswap V4: hook permission flag vs callbacks, currency delta settlement
     before/after unlock, reentrancy through unlock callbacks
   - Permit/allowance: front-run initialization, nonce/signature replay,
     SafeTransferLib/no-code token assumptions, spender/amount/domain checks
   - Accounting: round-down/donation/first-depositor inflation, share price,
     fee-on-transfer mismatch, unchecked ERC20 return values
   - Proxy/diamond: selector collisions, initialization/front-run, facet
     upgrade/storage collision, delegatecall trust
   - Cross-chain/CosmWasm: sender/chain validation, replay, remote trust,
     privileged execute paths
3. **Confirm with counterexample**: construct a local Foundry/CosmWasm test or
   trace showing the invariant violation and asset impact.
4. **Rank** by exploitability and black-box attainability; reject theoretical
   issues without reachable trigger.

## Guardrails

Treat protocol upgrades/version constraints as part of evidence; test against
the exact dependency commit/version used by the target.

## Research basis

- Source lead: https://github.com/omermaksutii/RugProof (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["uniswap", "poolmanager", "unlock", "hook", "permit", "safeTransfer", "delegatecall", "facet", "selector", "lock", "delta", "invariant"]
optional = ["forge", "slither", "solc", "python3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
