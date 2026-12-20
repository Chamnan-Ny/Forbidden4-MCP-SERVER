# CTF Forensics - Linux and Application Forensics - Ethereum / Blockchain Transaction Tracing (Defenit CTF 2020)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-282F135FA558FC4C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/linux-forensics.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#ethereum-blockchain-transaction-tracing-defenit-ctf-2020
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** CTF Skills
**Difficulty:** 

## Description

s.

## Concept

Apply the documented Ethereum / Blockchain Transaction Tracing (Defenit CTF 2020) technique when a challenge shows the same pattern.

## Objective

Apply the documented Ethereum / Blockchain Transaction Tracing (Defenit CTF 2020) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- s.
- Ethereum / Blockchain Transaction Tracing (Defenit CTF 2020)

## Tools

python

## Phases

### analysis: Recognize Ethereum / Blockchain Transaction Tracing (Defenit CTF 2020)

s.

### exploitation: Ethereum / Blockchain Transaction Tracing (Defenit CTF 2020)

Apply the documented ethereum / blockchain transaction tracing (defenit ctf 2020) technique with challenge-specific parameters and inspect the result.

```python
import requests
from collections import defaultdict

def trace_ethereum_transactions(address, api_key, depth=3):
    """Trace ETH transactions through tumbler hops"""
    url = f"https://api.etherscan.io/api?module=account&action=txlist&address={address}&apikey="
    r = requests.get(url)
    txs = r.json()["result"]

    graph = defaultdict(list)
    for tx in txs:
        graph[tx["from"]].append({
            "to": tx["to"],
            "value": int(tx["value"]) / 1e18,  # Wei to ETH
            "timestamp": int(tx["timeStamp"])
        })

    # Heuristics for tumbler detection:
    # 1. Amount correlation: input ~= output (minus fee)
    # 2. Timing: outputs follow inputs within minutes/hours
    # 3. Fan-out pattern: one input splits to many outputs
    # 4. Round amounts: tumblers often use round ETH values

    # Filter by transaction count (skip high-volume faucets/exchanges)
    suspicious = {addr: txs for addr, txs in graph.items()
                  if 5 < len(txs) < 100}  # Not faucet, not end-user

    return suspicious

# Tools for blockchain forensics:
# - Etherscan API: transaction history, internal transactions
# - Blockchair: multi-chain explorer (BTC, ETH, etc.)
# - Chainalysis Reactor: commercial but referenced in CTFs
# - breadcrumbs.app: free transaction visualization
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/linux-forensics.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/linux-forensics.md#ethereum-blockchain-transaction-tracing-defenit-ctf-2020

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
