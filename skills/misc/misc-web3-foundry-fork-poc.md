---
id: misc-web3-foundry-fork-poc
name: Foundry PoC and mainnet-fork exploit reproduction
description: "Write reproducible Foundry exploit PoCs, reproduce historical hacks on a fork, and validate profit/state outcomes with assertions and local tests."
category: misc
triggers: ["foundry", "forge test", "fork", "poc", "exploit reproduction", "mainnet fork", "defihacklabs", "solidity test", "anvil"]
tools: ["python3"]
optional_tools: ["forge", "cast", "anvil", "solc", "python3"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, misc-web3-ethereum]
references: [skill:misc-category-overview, skill:misc-web3-ethereum]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/awarexone/web3-bug-bounty-hunting-ai-skills"
source_license: "MIT"
---
# Foundry PoC and mainnet-fork exploit reproduction

Use for smart-contract challenges or exploit reports that require a runnable
proof rather than a textual suspicion.

## Workflow

1. **Set up a minimal test harness**: contract/test file, RPC/fork block if
   available, impersonation/funding via `vm.deal`/`deal`, attacker and victim
   actors, target interfaces/ABIs, and initial-state assertions.
2. **Recreate preconditions**: deploy or attach to the target contracts, set
   balances/oracle state/time, then write one test step per exploit stage.
3. **Assert impact**: measure attacker profit, victim loss, invariant break,
   emitted events, or `isSolved()`; include negative control or assert no
   unintended privileged shortcut.
4. **Debug reproducibility**: use `forge test -vvvv`, traces/decoding, call
   depth, gas; check block number, chain ID, token decimals, slippage, and
   compiler/optimizer differences. If a historical hack needs mainnet liquidity,
   fork at the documented block.
5. **Deliver**: runnable test command, expected output, parameters, and
   limitations (fork-only vs local deploy).

## Guardrails

Never send live transactions or use real keys. If the PoC cannot prove
profit/win condition, label it a reproducer/hypothesis and continue auditing.

## Research basis

- Source lead: https://github.com/awarexone/web3-bug-bounty-hunting-ai-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["pragma solidity", "contract ", "interface ", "function ", "test", "fork", "deal", "vm.", "swap", "flashloan", "balance"]
optional = ["forge", "cast", "anvil", "solc", "python3"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
