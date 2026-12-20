---
id: reverse-category-overview
name: Reverse engineering category workflow
description: Category-level reverse workflow: static triage, strings/symbols, decompilation, dynamic debugging, VM/bytecode reconstruction, and algorithm reimplementation.
category: reverse
version: 1.0.0
level: category
triggers: [reverse, reverse engineering, crackme, decompile, disassemble, bytecode, virtual machine]
tools: []
artifacts: []
requires: []
auto: false
trusted: true
priority: 60
network: false
validation: authored
evaluation_status: authored
depends_on: []
references: []
created_at: 2026-12-20
updated_at: 2026-12-20
---
# Reverse engineering category workflow

## Workflow

1. Triage binary format, architecture, imports, strings, and packed/VM indicators.
2. Combine static decompilation/disassembly with dynamic debugging and controlled inputs.
3. Reconstruct the validation algorithm, reimplement it in Python, and recover/verify the flag from evidence.
