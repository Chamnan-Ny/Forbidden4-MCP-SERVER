---
id: gap-stego-spectrogram-audio
name: Audio spectrogram and tone analysis
description: Read WAV samples, print dominant frequencies over time, and look for FSK/DTMF/spectrogram text.
category: stego
triggers: [spectrogram, audio, dtmf, fsk, wav]
tools: [python3, ffmpeg]
artifacts: [.wav, .mp3, .flac, .ogg]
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
# Audio spectrogram

## Steps

### 1. Analyze dominant frequencies

```python
import wave
from pathlib import Path
try:
    import numpy as np
except Exception as exc:
    print("numpy missing", exc)
    raise SystemExit(0)

path = Path(r"{attachment}")
if path.suffix.lower() != ".wav":
    import subprocess
    wav = Path("/tmp/audio.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-i", str(path), "-ac", "1", "-ar", "22050", str(wav)],
        check=True, capture_output=True,
    )
    path = wav
try:
    with wave.open(str(path), "rb") as handle:
        rate = handle.getframerate()
        channels = handle.getnchannels()
        width = handle.getsampwidth()
        frames = handle.readframes(handle.getnframes())
    dtype = {1: np.int8, 2: np.int16, 4: np.int32}.get(width, np.int16)
    data = np.frombuffer(frames, dtype=dtype).astype(float)
    if channels > 1:
        data = data.reshape(-1, channels).mean(axis=1)
    # Scan the whole recording, not just the first 30 seconds: CTF audio
    # payloads are often placed late in a long track. One line per 5-second
    # block keeps a 30+ minute file readable while still covering the tail.
    window = max(256, rate * 5)
    printed = 0
    for start in range(0, len(data) - window + 1, window):
        chunk = data[start:start + window]
        spectrum = np.abs(np.fft.rfft(chunk))
        freq = np.fft.rfftfreq(len(chunk), 1 / rate)
        top = freq[np.argsort(spectrum)[-3:]]
        print(round(start / rate, 1), sorted(round(float(f), 1) for f in top))
        printed += 1
        if printed >= 2000:
            print("... output capped at 2000 five-second blocks ...")
            break
except Exception as exc:
    print("audio parse failed", exc)
```

## Expected

Tone frequencies that encode Morse/DTMF/FSK, or an obvious spectrogram pattern.
