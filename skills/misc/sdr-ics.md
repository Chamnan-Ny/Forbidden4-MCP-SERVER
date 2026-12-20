---
id: gap-misc-sdr-ics
name: SDR and ICS protocols
description: Inspect IQ captures/ICS traffic for modulation and process values.
category: misc
triggers: [sdr, iq, ics, modbus, dnp3]
tools: [python3, strings, binwalk]
artifacts: [.cf32, .wav, .bin, .pcap]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [misc-category-overview, challenge-site-specific-rules-7f92dc]
references: [skill:misc-category-overview, skill:challenge-site-specific-rules-7f92dc]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# SDR / ICS

## Steps

### 1. Identify the capture

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'modbus|dnp3|flag|frequency|sample' | head -60
```

### 2. Inspect raw samples

```python
from pathlib import Path
data = Path(r"{attachment}").read_bytes()
print("size", len(data), "head", data[:64].hex())
```

## Expected

A modulation/frequency clue, ICS register, or the flag.
