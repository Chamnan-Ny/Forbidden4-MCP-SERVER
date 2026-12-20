---
id: misc-web3-client-node-auditor
name: Blockchain node/client security audit
description: "Audit blockchain node implementations in Go, Rust, or C/C++ across P2P, consensus, RPC, mempool, and memory-safety bug families."
category: misc
triggers: ["blockchain node", "client audit", "geth", "reth", "bitcoin core", "p2p", "consensus", "mempool", "rpc security", "go rust cc", "validator"]
tools: ["python3"]
optional_tools: ["go", "cargo", "clang", "gdb", "python3", "rg"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 85
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, misc-web3-ethereum]
references: [skill:misc-category-overview, skill:misc-web3-ethereum]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/DarkNavySecurity/web3-skills"
source_license: "MIT"
---
# Blockchain node/client security audit

Use for source/binary audits of blockchain clients, nodes, or consensus
components where bugs live outside smart contracts.

## Workflow

1. **Map attack surfaces**: P2P handshake/message decoding, peer discovery/
   eclipse, block/transaction validation, fork choice/consensus, mempool/relay,
   RPC/IPC/WebSocket auth, database/storage, and FFI/unsafe/native code.
2. **Prioritize bug families**: consensus divergence, panic/crash DoS from
   untrusted messages, unbounded memory/CPU, integer/oversized-length bugs,
   missing signature/chain-ID checks, peer scoring/auth bypass, RPC method
   authorization/deserialization, and Rust/C/C++ unsafe memory errors.
3. **Trace data flow** from untrusted network/RPC bytes to state transitions
   and persistent storage; check resource limits, locking/race conditions, and
   error handling during partial sync.
4. **Build a local PoC**: unit/integration test or crafted message against a
   local node/devnet; assert the divergence, crash, bypass, or resource
   exhaustion. Record logs/trace.
5. **Report** with protocol phase, affected function/line, precondition, and
   fix guidance.

## Guardrails

Run only local/devnet nodes in an authorized environment; never send crafted
messages to public peers/networks.

## Research basis

- Source lead: https://github.com/DarkNavySecurity/web3-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["p2p", "consensus", "mempool", "rpc", "block", "peer", "validator", "header", "sync", "transaction", "unsafe", "unwrap"]
optional = ["go", "cargo", "clang", "gdb", "python3", "rg"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
