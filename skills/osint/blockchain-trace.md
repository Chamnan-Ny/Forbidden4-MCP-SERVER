---
id: gap-osint-blockchain-trace
name: Blockchain transaction tracing
description: Trace addresses/transactions through a public explorer API.
category: osint
triggers: [blockchain, transaction, address, explorer]
tools: [curl, grep]
artifacts: []
requires: [target]
auto: true
trusted: true
priority: 82
network: true
validation: authored
version: 1.0.0
level: advanced
depends_on: [osint-category-overview, challenge-cache-me-outside-8dd8c9]
references: [skill:osint-category-overview, skill:challenge-cache-me-outside-8dd8c9]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Blockchain tracing

## Steps

### 1. Query an explorer API

```bash
curl -sS --max-time 15 "https://blockchain.info/rawaddr/{target}" 2>/dev/null | head -c 5000
```

### 2. Trace transactions

```bash
curl -sS --max-time 15 "https://blockchain.info/unconfirmed-transactions?format=json" 2>/dev/null | head -c 2000
```

## Expected

Transaction graph, linked addresses, or a flag in transaction data.
