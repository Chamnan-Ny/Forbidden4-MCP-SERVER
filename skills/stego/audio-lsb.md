---
id: gap-stego-audio-lsb
name: Audio LSB extraction
description: Extract LSB payloads from WAV/audio samples.
category: stego
triggers: [audio lsb, wav, lsb, samples]
tools: [python3, ffmpeg]
artifacts: [.wav, .raw]
requires: [attachment]
auto: true
trusted: true
priority: 80
network: false
validation: authored
version: 1.0.0
level: technique
depends_on: [stego-category-overview, challenge-syncopated-beat-stego-e6b013]
references: [skill:stego-category-overview, skill:challenge-syncopated-beat-stego-e6b013]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
---
# Audio LSB

## Steps

### 1. Extract sample LSBs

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
with wave.open(str(path), "rb") as handle:
    width = handle.getsampwidth()
    frames = handle.readframes(handle.getnframes())
print("width", width, "bytes", len(frames))
bits = [byte & 1 for byte in frames]
out = bytearray()
for i in range(0, len(bits) - 7, 8):
    out.append(int("".join(str(b) for b in bits[i:i + 8]), 2))
print(bytes(b for b in out if 32 <= b < 127)[:400])
```

## Expected

A readable audio LSB payload or the flag.
