---
id: gap-reverse-plc
name: PLC and industrial firmware
description: Inspect PLC project/firmware files and recover ladder-logic constants.
category: reverse
triggers: [plc, industrial, ladder, scada]
tools: [binwalk, strings, file]
artifacts: [.bin, .pcap, .zip, .xml]
requires: [attachment]
auto: true
trusted: true
priority: 81
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-pre-4e0130]
references: [skill:reverse-category-overview, skill:challenge-pre-4e0130]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# PLC

## Steps

### 1. Identify the project/firmware

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -40
strings -a "{attachment}" | grep -aiE 'flag|password|coil|register|PLC|SCADA' | head -120
```

## Expected

Ladder-logic constants, credentials, or the flag in project data.
