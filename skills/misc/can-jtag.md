---
id: gap-misc-can-jtag
name: CAN bus and JTAG/UART
description: Inspect CAN/JTAG/UART captures and firmware for bus data or debug access.
category: misc
triggers: [can, jtag, uart, bus]
tools: [binwalk, strings, file]
artifacts: [.bin, .log, .vcd, .sal]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-ios-app-extensions-cd88fb]
references: [skill:misc-category-overview, skill:challenge-ios-app-extensions-cd88fb]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# CAN / JTAG / UART

## Steps

### 1. Identify the capture/firmware

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aiE 'CAN|JTAG|UART|baud|flag' | head -80
```

### 2. Dump raw frames

```bash
xxd -g1 -l 512 "{attachment}" 2>/dev/null || od -An -tx1 -N512 "{attachment}"
```

## Expected

CAN IDs, UART baud/bytes, JTAG instructions, or the flag.
