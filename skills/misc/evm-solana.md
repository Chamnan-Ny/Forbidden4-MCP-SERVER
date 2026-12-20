---
id: gap-misc-evm-solana
name: EVM and Solana contract triage
description: Inspect contract bytecode/state and query chain RPC for balances/storage.
category: misc
triggers: [evm, solana, solidity, smart contract]
tools: [python3, curl]
artifacts: [.sol, .json, .bin]
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-spectra-69db68]
references: [skill:misc-category-overview, skill:challenge-spectra-69db68]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# EVM / Solana

## Steps

### 1. Identify the chain and contract

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aE 'pragma solidity|solana|program|flag' | head -40
```

### 2. Query the RPC

```python
import json, urllib.request
url = "{target}"
for method, params in (("eth_chainId", []), ("eth_blockNumber", []), ("eth_accounts", [])):
    try:
        req = urllib.request.Request(url, data=json.dumps({"jsonrpc":"2.0","id":1,"method":method,"params":params}).encode(), headers={"Content-Type":"application/json"})
        print(method, urllib.request.urlopen(req, timeout=10).read().decode()[:1500])
    except Exception as exc:
        print(method, "failed", exc)
```

## Expected

Chain metadata, contract state, or a flag in storage/logs.
