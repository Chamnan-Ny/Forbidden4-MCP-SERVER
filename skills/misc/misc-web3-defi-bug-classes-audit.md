---
id: misc-web3-defi-bug-classes-audit
name: Web3/DeFi bug classes and smart-contract audit
description: "Audit Solidity/DeFi contracts across common bug classes: access control, oracle/flashloan, reentrancy, accounting, signatures, upgrades, and invariants."
category: misc
triggers: ["web3", "defi", "solidity", "smart contract", "reentrancy", "flash loan", "oracle manipulation", "access control", "erc20", "erc4626", "audit"]
tools: ["python3"]
optional_tools: ["forge", "cast", "solc", "slither", "aderyn", "python3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 87
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, blockchain-ctf-evm-solana-and-move]
references: [skill:misc-category-overview, skill:blockchain-ctf-evm-solana-and-move]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/awarexone/web3-bug-bounty-hunting-ai-skills"
source_license: "MIT"
---
# Web3/DeFi bug classes and smart-contract audit

Use when auditing a Solidity/EVM protocol or solving a Web3 CTF where the win
condition is on-chain state or a drained balance.

## Workflow

1. **Map protocol invariants**: roles/owners, asset custody, share/accounting
   formulas, price/oracle sources, external calls, upgrade/admin paths, and the
   setup contract's win condition.
2. **Check the high-yield classes** (from DeFi audit corpus):
   - access control/authorization and uninitialized owner/implementation
   - reentrancy (including read-only reentrancy, cross-function/cross-contract)
   - flash-loan/oracle/price manipulation and rounding/donation inflation
   - ERC4626/share accounting, fee-on-transfer/rebasing tokens, approval/permit
   - signature replay/malleability/EIP-1271/domain separation, account abstraction
   - upgradeability/proxy storage collision/delegatecall/initialization
   - cross-chain message replay/trusted-remote, DoS/gas griefing/liquidation
3. **Trace token flows**: exact balance deltas for attacker and protocol across
   every call; a bug must produce profit or violate the stated invariant.
4. **Build a local exploit test**: Foundry/Anchor test or fork; assert pre/post
   balances/state and the challenge win condition. Verify no false positive from
   test setup or privileged helper.
5. **Report**: root cause, affected path, exact PoC calls, impact, and minimal
   fix recommendation.

## Guardrails

Do not broadcast transactions to public networks; use local/fork tests unless
explicitly authorized. Keep private keys/test accounts separate.

## Research basis

- Source lead: https://github.com/awarexone/web3-bug-bounty-hunting-ai-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["pragma solidity", "contract ", "modifier ", "external", "public", "transfer", "approve", "oracle", "price", "withdraw", "deposit", "delegatecall"]
optional = ["forge", "cast", "solc", "slither", "aderyn", "python3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
