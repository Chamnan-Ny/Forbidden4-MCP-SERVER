---
id: gap-stego-audio-staircase
name: Staircase tone ASCII decoding
description: Decode tone-staircase frequencies into ASCII symbols from a WAV file.
category: stego
triggers: [staircase, spectrogram, tone, frequency, audio]
tools: [python3, ffmpeg]
artifacts: [.wav, .raw]
requires: [attachment]
auto: true
trusted: true
priority: 83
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
# Staircase tone ASCII

## Steps

### 1. Measure each symbol frequency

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
slot = max(256, int(rate * 0.2))
chars = []
for start in range(0, len(data) - slot + 1, slot):
    chunk = data[start:start + slot]
    spectrum = np.abs(np.fft.rfft(chunk))
    freq = np.fft.rfftfreq(len(chunk), 1 / rate)
    peak = float(freq[int(np.argmax(spectrum))])
    code = round((peak - 1000) / 50)
    if 32 <= code < 127:
        chars.append(chr(code))
    print(round(peak, 1), code)
print("decoded", "".join(chars))
```

## Expected

The ASCII/flag encoded by `f = 50*ASCII + 1000`.
