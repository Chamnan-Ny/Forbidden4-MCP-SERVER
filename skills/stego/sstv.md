---
id: gap-stego-sstv
name: SSTV and advanced audio modes
description: Decode SSTV and non-DTMF audio modes from recordings.
category: stego
triggers: [sstv, audio, robot, spectrum]
tools: [python3, strings, ffmpeg]
artifacts: [.wav, .mp3, .ogg]
requires: [attachment]
auto: true
trusted: true
priority: 78
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [stego-category-overview, challenge-syncopated-beat-stego-e6b013]
references: [skill:stego-category-overview, skill:challenge-syncopated-beat-stego-e6b013]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# SSTV / advanced audio

## Steps

### 1. Inspect the recording

```bash
file "{attachment}"
strings -a "{attachment}" | grep -aiE 'SSTV|robot|flag' | head -40
```

### 2. Analyze sample timing

```python
import wave
from pathlib import Path
import subprocess
path = Path(r"{attachment}")
if path.suffix.lower() != ".wav":
    wav = Path("/tmp/audio.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(path), "-ac", "1", "-ar", "22050", str(wav)],
        check=True, capture_output=True,
    )
    path = wav
try:
    with wave.open(str(path), "rb") as handle:
        print(handle.getframerate(), handle.getnchannels(), handle.getnframes())
except Exception as exc:
    print("not wav", exc)
```

## Expected

An SSTV mode/recording that decodes to an image or the flag.
