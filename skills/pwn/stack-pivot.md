---
id: gap-pwn-stack-pivot
name: Stack pivot
description: Find leave/xchg gadgets and pivot into a controlled buffer.
category: pwn
triggers: [stack pivot, leave ret, xchg, rsp]
tools: [ROPgadget, ropper, objdump]
artifacts: []
requires: [attachment]
auto: true
trusted: true
priority: 83
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [pwn-category-overview, challenge-buffer-overflow-guide-2-general-steps-5327d0]
references: [skill:pwn-category-overview, skill:challenge-buffer-overflow-guide-2-general-steps-5327d0]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Stack pivot

## Steps

### 1. Find pivot gadgets

```bash
ROPgadget --binary "{attachment}" --only 'leave|ret|xchg|pop|rsp' 2>/dev/null | head -60
ropper --file "{attachment}" --search 'leave; ret' 2>/dev/null | head -20
```

### 2. Locate controlled buffers

```bash
objdump -d -M intel "{attachment}" 2>/dev/null | grep -B4 -A8 -E 'read@plt|fgets|gets' | head -120
```

## Expected

A `leave; ret`/`xchg rsp` gadget and a buffer whose address is known or leaked.
