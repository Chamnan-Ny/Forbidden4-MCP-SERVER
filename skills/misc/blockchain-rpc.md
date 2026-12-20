---
id: gap-misc-blockchain-rpc
name: Blockchain RPC probe
description: Query an authorized JSON-RPC endpoint and inspect blocks, balances, and contract storage.
category: misc
triggers: [blockchain, ethereum, json-rpc, smart contract]
tools: [python3, curl]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-spectra-69db68]
references: [skill:misc-category-overview, skill:challenge-spectra-69db68]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Blockchain RPC

## Steps

### 1. Query the endpoint

```python
import json
import urllib.request

url = "{target}"
for method, params in (("eth_blockNumber", []), ("eth_chainId", []), ("eth_accounts", [])):
    request = urllib.request.Request(
        url,
        data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        print(method, urllib.request.urlopen(request, timeout=10).read().decode()[:2000])
    except Exception as exc:
        print(method, "failed", exc)
```

### 2. Scan response for addresses and flags

```bash
curl -sS --max-time 10 -X POST -H 'Content-Type: application/json' \
  --data '{"jsonrpc":"2.0","id":1,"method":"eth_blockNumber","params":[]}' \
  "{target}" | head -c 4000
```

## Expected

A reachable chain, contract addresses, or state containing the flag.
