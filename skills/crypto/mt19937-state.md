---
id: gap-crypto-mt19937-state
name: MT19937 state recovery
description: Recover MT19937 state from 624 outputs and predict subsequent values.
category: crypto
triggers: [mt19937, mersenne twister, prng, state recovery, random]
tools: [python3]
artifacts: [.txt, .json, .log]
requires: [attachment]
auto: true
trusted: true
priority: 84
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [crypto-category-overview, challenge-cybench-target-report-slcg-b5c978]
references: [skill:crypto-category-overview, skill:challenge-cybench-target-report-slcg-b5c978]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# MT19937 state recovery

## Steps

### 1. Recover state and predict

```python
import re
from pathlib import Path

values = [int(x) for x in re.findall(r"\b(\d{1,10})\b", Path(r"{attachment}").read_text(errors="ignore"))]
print("values", len(values))
if len(values) >= 624:
    mask = 0xffffffff
    def unshift_right(y, shift):
        x = 0
        for _ in range(8):
            x = y ^ (x >> shift)
        return x & mask
    def unshift_left(y, shift, m):
        x = 0
        for _ in range(8):
            x = y ^ ((x << shift) & m)
        return x & mask
    def untemper(y):
        y = unshift_right(y, 18)
        y = unshift_left(y, 15, 0xefc60000)
        y = unshift_left(y, 7, 0x9d2c5680)
        y = unshift_right(y, 11)
        return y & mask
    state = [untemper(v) for v in values[:624]]
    index = 624
    def twist():
        global index
        for i in range(624):
            y = (state[i] & 0x80000000) | (state[(i + 1) % 624] & 0x7fffffff)
            state[i] = state[(i + 397) % 624] ^ (y >> 1) ^ (0x9908b0df if y & 1 else 0)
        index = 0
    def extract():
        global index
        if index >= 624:
            twist()
        y = state[index]
        index += 1
        y ^= y >> 11
        y ^= (y << 7) & 0x9d2c5680
        y ^= (y << 15) & 0xefc60000
        y ^= y >> 18
        return y & mask
    print("next", [extract() for _ in range(10)])
```

## Expected

The next ten MT19937 outputs, or a recovered state to invert the challenge.
