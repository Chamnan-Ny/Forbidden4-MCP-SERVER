---
id: gap-forensics-mainframe-forensics
name: Mainframe/appliance forensics
description: Triage mainframe dumps and proprietary appliance images.
category: forensics
triggers: [mainframe, appliance, dump, proprietary]
tools: [strings, binwalk, file]
artifacts: [.bin, .img, .dmp]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [forensics-category-overview, challenge-volatility-4c775f]
references: [skill:forensics-category-overview, skill:challenge-volatility-4c775f]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Mainframe / appliance

## Steps

### 1. Identify and scan

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aiE 'flag|CICS|COBOL|admin|password' | head -100
```

## Expected

Job/transaction records, credentials, or the flag.
