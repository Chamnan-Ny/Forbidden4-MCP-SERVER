---
id: gap-misc-i2c-spi
name: I2C/SPI and logic analysis
description: Extract I2C/SPI/UART traffic from logic captures or firmware and decode bytes.
category: misc
triggers: [i2c, spi, uart, logic analyzer, hardware]
tools: [binwalk, strings, python3]
artifacts: [.sr, .sal, .vcd, .bin, .logic]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, challenge-bonus-objective-hidden-story-5368d9]
references: [skill:misc-category-overview, skill:challenge-bonus-objective-hidden-story-5368d9]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# I2C / SPI

## Steps

### 1. Inspect the capture/firmware

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aiE 'i2c|spi|uart|baud|flag' | head -60
```

### 2. Dump bytes for manual decoding

```bash
xxd -g1 -l 512 "{attachment}" 2>/dev/null || od -An -tx1 -N512 "{attachment}"
```

## Expected

A logic-decoded byte stream, baud/address clues, or the flag.
