---
id: gap-reverse-solidity-evm
name: Solidity/EVM bytecode reversing
description: Inspect EVM bytecode/ABI and identify storage checks or hidden functions.
category: reverse
triggers: [solidity, evm, bytecode, smart contract]
tools: [strings, binwalk, python3]
artifacts: [.sol, .bin, .hex, .json]
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-reloaded-4bf895]
references: [skill:reverse-category-overview, skill:challenge-reloaded-4bf895]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Solidity / EVM

## Steps

### 1. Inspect bytecode/ABI

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aE 'solidity|flag|function|storage' | head -60
binwalk "{attachment}" 2>/dev/null | head -30
```

### 2. Disassemble hex bytecode

```python
from pathlib import Path
text = Path(r"{attachment}").read_text(errors="ignore").strip()
if text.startswith("0x"):
    text = text[2:]
print("bytes", len(text) // 2)
print(text[:400])
```

## Expected

Function selectors, storage layout, or a hidden flag check.
