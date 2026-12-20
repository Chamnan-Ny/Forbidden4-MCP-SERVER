---
id: gap-misc-rf-hardware
name: RF and hardware signal triage
description: Inspect WAV/RF captures and firmware/binaries for encoded signals or flags.
category: misc
triggers: [rf, sdr, hardware, i2c, firmware, signal]
tools: [python3, binwalk, strings]
artifacts: [.wav, .bin, .raw, .sig]
requires: [attachment]
auto: true
trusted: true
priority: 82
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [misc-category-overview, script-solver-0726ba]
references: [skill:misc-category-overview, skill:script-solver-0726ba]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# RF / hardware

## Steps

### 1. Inspect the artifact

```bash
file "{attachment}"
binwalk "{attachment}" 2>/dev/null | head -60
strings -a "{attachment}" | grep -aE 'flag|i2c|spi|uart|baud|frequency' | head -60
```

### 2. Analyze WAV/raw samples

```python
import wave
from pathlib import Path
try:
    import numpy as np
except Exception:
    raise SystemExit(0)
try:
    with wave.open(r"{attachment}", "rb") as handle:
        rate = handle.getframerate()
        data = np.frombuffer(handle.readframes(handle.getnframes()), dtype=np.int16)
    spectrum = np.abs(np.fft.rfft(data[:min(len(data), rate * 10)]))
    freq = np.fft.rfftfreq(min(len(data), rate * 10), 1 / rate)
    print("rate", rate, "top", [round(float(f), 1) for f in freq[np.argsort(spectrum)[-10:]]])
except Exception as exc:
    print("not a wav", exc)
```

## Expected

A carrier frequency, decoded bitstream, firmware string, or flag.
