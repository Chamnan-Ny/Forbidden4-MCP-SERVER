---
id: crypto/ecdh-confirmation-oracle
name: ECDH confirmation oracle
description: Attack a live ECDH desk that accepts arbitrary points and confirms d*P.
category: crypto
triggers: [ecdh, invalid curve, clearing desk, confirmation, settle, static key, small order, point order]
tools: [python3, sage]
requires: [target]
auto: true
trusted: true
priority: 90
network: true
sandbox: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [crypto-category-overview, challenge-secret-code-186-solves-50-points-e1ada7]
references: [skill:crypto-category-overview, skill:challenge-secret-code-186-solves-50-points-e1ada7]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# ECDH confirmation oracle

## Steps

### 1. Search the confirmation tag, then recover the static key

```python
import json
import os

from ctf_hunter_mcp.ecdh_oracle import run_attack, run_tag_search

target = r"{target}"
cache = r"{workspace}/ecdh_points.json"
words = [
    item
    for item in os.environ.get("CTF_HUNTER_ECDH_WORDS", "").split(",")
    if item
]
tag = ""
try:
    found = run_tag_search(
        target, points_path=cache, words=words, max_seconds=45
    )
    print(json.dumps({"stage": "tag_search", **found}))
    if found.get("found"):
        tag = found.get("tag_hex", "")
except Exception as exc:
    print(json.dumps({"stage": "tag_search", "error": str(exc)}))

result = run_attack(
    target,
    points_path=cache,
    tag_hex=tag,
    words=words,
    timeout=90,
    tag_search_seconds=1,
    max_queries=40,
)
print(json.dumps({"stage": "attack", **result.as_dict()}))
```

## Expected

`tag_search` returns the fixed confirmation tag (or the attack falls back to the
null-divisibility oracle). `run_attack` returns `settled: true` and the flag from
the desk. The MCP wrapper records the service acceptance automatically.

## Notes

- The tag is a service secret: never write it into a playbook or write-up.
- A null confirmation means `d * P` is the point at infinity (residue 0).
- Point generation needs SageMath; a cached `ecdh_points.json` avoids reruns.
