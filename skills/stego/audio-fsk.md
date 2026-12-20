---
id: gap-stego-audio-fsk
name: Bell-202 FSK audio decoding
description: Decode 1200/2200 Hz Bell-202 FSK bit slots from a WAV recording.
category: stego
triggers: [fsk, bell-202, 1200, 2200, audio, tone]
tools: [python3, ffmpeg]
artifacts: [.wav, .raw]
requires: [attachment]
auto: true
trusted: true
priority: 84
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
# Bell-202 FSK

## Steps

### 1. Decode bit slots

```python
import wave
from pathlib import Path
import numpy as np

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
    rate = handle.getframerate()
    channels = handle.getnchannels()
    width = handle.getsampwidth()
    frames = handle.readframes(handle.getnframes())
dtype = {1: np.int8, 2: np.int16, 4: np.int32}.get(width, np.int16)
data = np.frombuffer(frames, dtype=dtype).astype(float)
if channels > 1:
    data = data.reshape(-1, channels).mean(axis=1)
slot = max(256, int(rate * 0.15))
bits = []
for start in range(0, len(data) - slot + 1, slot):
    chunk = data[start:start + slot]
    spectrum = np.abs(np.fft.rfft(chunk))
    freq = np.fft.rfftfreq(len(chunk), 1 / rate)
    peak = float(freq[int(np.argmax(spectrum))])
    bits.append(0 if abs(peak - 1200) < abs(peak - 2200) else 1)
print("bits", len(bits))
for offset in range(8):
    chunk = bits[offset:]
    out = bytearray()
    for i in range(0, len(chunk) - 7, 8):
        out.append(int("".join(str(b) for b in chunk[i:i+8]), 2))
    text = bytes(b for b in out if 32 <= b < 127)
    if len(text) > 8:
        print(offset, text[:300])
```

## Expected

The ASCII/flag decoded from the Bell-202 bitstream.
