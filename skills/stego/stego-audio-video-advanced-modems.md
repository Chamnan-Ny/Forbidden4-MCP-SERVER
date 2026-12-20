---
id: stego-audio-video-advanced-modems
name: Advanced audio/video stego and modem decoding
description: "Decode audio/video stego including spectrograms, DTMF/SSTV, FSK/PSK/OFDM modems, hidden frames, and auxiliary data tracks."
category: stego
triggers: ["audio stego", "video stego", "spectrogram", "dtmf", "sstv", "fsk", "psk", "ofdm", "modem", "wav", "mp3", "mp4", "sstv", "sdr"]
tools: ["python3"]
optional_tools: ["ffmpeg", "sox", "minimodem", "fldigi", "qsstv", "tesseract", "python3", "binwalk"]
artifacts: []
requires: ["attachment"]
auto: true
trusted: true
priority: 86
network: false
validation: authored
version: 1.0.0
level: advanced
depends_on: [stego-category-overview, stego-bitplanes-spectrogram]
references: [skill:stego-category-overview, skill:stego-bitplanes-spectrogram]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: authored
source_url: "https://github.com/ljagiello/ctf-skills"
source_license: "MIT"
---
# Advanced audio/video stego and modem decoding

Use when a challenge provides audio/video media and the payload is in
waveform, frames, tracks, or side channels rather than plain strings.

## Workflow

1. **Container/stream inventory**: inspect codecs/chapters/subtitles/attachments/
   metadata, extract all audio tracks and frames; use `ffprobe`/`ffmpeg` on a
   copy. Check trailing bytes, ID3/APIC/comment tags, and spectrogram images.
2. **Audio waveform**:
   - LSB/bit-plane extraction from PCM samples (8/16/24-bit, stereo/phase)
   - tone/DTMF/SSTV/FSK/PSK/OFDM decoding; identify baud rate, carrier
     frequency, framing/checksum and try minimodem/fldigi/custom demodulator
   - spectrogram/visual spectrum text/QR, echo/phase coding, reversed/looped
     clips; resample/denoise/filter as needed
3. **Video**: extract key/all frames, inspect per-frame LSB/watermark, QR/
   barcode/tesseract OCR, audio track, subtitle/attachment streams, frame
   order/timing; reconstruct hidden frames or data from pixel differences.
4. **Verify**: decoded payload must pass expected format/CRC or produce a
   coherent message/flag. Record track/frame indices and extraction script.

## Guardrails

Keep original media intact; work on extracted copies. For radio hardware files
use the hardware/SDR skill; this skill focuses on offline media analysis.

## Research basis

- Source lead: https://github.com/ljagiello/ctf-skills (MIT)
- Distilled and adapted for CTF Hunter's tool and evidence model; no third-party scripts were copied or executed.

## Safe local triage

```python
import shutil
from pathlib import Path

target = Path(r"{attachment}")
terms = ["wav", "mp3", "flac", "mp4", "mkv", "ogg", "riff", "fmt ", "aud", "vide", "id3", "vorbis"]
optional = ["ffmpeg", "sox", "minimodem", "fldigi", "qsstv", "tesseract", "python3", "binwalk"]
data = target.read_bytes()[:2_000_000] if target.is_file() else b""
lower = data.lower()
text = lower.decode("utf-8", errors="ignore")
hits = [term for term in terms if term.lower().encode() in lower or term.lower() in text]
print("artifact:", target.name, "bytes:", len(data), "signal_hits:", hits)
print("available_helpers:", {name: bool(shutil.which(name)) for name in optional})
```
