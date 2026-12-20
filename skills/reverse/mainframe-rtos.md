---
id: gap-reverse-mainframe-rtos
name: Mainframe and RTOS reversing
description: Triage mainframe/RTOS firmware and recover validation constants.
category: reverse
triggers: [mainframe, rtos, firmware, cobol, zos]
tools: [file, strings, binwalk]
artifacts: [.bin, .img, .rom]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [reverse-category-overview, challenge-zerion-malware-1315-solves-50-points-a69241]
references: [skill:reverse-category-overview, skill:challenge-zerion-malware-1315-solves-50-points-a69241]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Mainframe / RTOS

## Steps

### 1. Identify the image

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aiE 'flag|COBOL|CICS|RTOS|FreeRTOS|Zephyr' | head -100
```

## Expected

A load module, RTOS task table, validation string, or the flag.
