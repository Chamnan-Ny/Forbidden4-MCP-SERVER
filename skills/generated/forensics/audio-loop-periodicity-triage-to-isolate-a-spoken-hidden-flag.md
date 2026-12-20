---
id: audio-loop-periodicity-triage-to-isolate-a-spoken-hidden-flag
name: Audio Loop/Periodicity Triage to Isolate a Spoken Hidden Flag
description: Long audio files (tens of minutes) are often a short clip looped thousands of times to look like music or padding. The payload is usually a single non-repeating insert (speech, tones, or a different motif). Detect literal repetition with per-second normalized cross-correlation, map the loop breaks, isolate the only unique segment, then transcribe it with local ASR. Works on CBR MP3 where spectrogram text and LSB methods fail.
category: forensics
triggers: [long audio, exact repetition, single non-repeating segment, spoken flag, audio, loop, periodicity, triage, isolate, spoken]
tools: [mpg123, python3, numpy]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: audio-loop-periodicity-hidden-speech
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
optional_tools: [scipy, faster-whisper, steganography-mcp]
---
# Audio Loop/Periodicity Triage to Isolate a Spoken Hidden Flag

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `audio-loop-periodicity-hidden-speech.json` (`TECH-E5E66B02D0900325`)
**Source validation:** `tested`

## When to use

- long audio
- exact repetition
- single non-repeating segment
- spoken flag

## Steps

### 1. Hash and triage the container

Record custody hash and identify format, bitrate, duration, encoder metadata.

```bash
sha256sum challenge.mp3 && file challenge.mp3 && exiftool challenge.mp3 | head -40
```

**Expected:** CBR MP3, duration and encoder identified; ID3 block noted for later.

### 2. Rule out container-level hiding

Run MP3 structural checks before touching the signal: trailing data, frame gaps, padding anomalies, ID3 padding.

```bash
steganography MCP: mp3_detect / mp3_structure / mp3_padding / mp3_sample_analysis
```

**Expected:** No appended data, no inter-frame gaps, no abnormal padding => payload is in the audio signal, not the container.

### 3. Decode to PCM

Decode the whole file to WAV for signal analysis.

```bash
mpg123 -q -w /tmp/audio.wav challenge.mp3
```

**Expected:** Complete PCM decode; check channel correlation (dual-mono is common).

### 4. Per-second periodicity scan

Normalize each 1-second block and correlate with the next; low similarity marks loop breaks or unique inserts.

```python
import numpy as np, wave
w=wave.open('/tmp/audio.wav'); sr=w.getframerate()
x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).reshape(-1,2).mean(axis=1).astype(np.float32)
sec=len(x)//sr; Y=x[:sec*sr].reshape(sec,sr)
Yn=Y-Y.mean(axis=1,keepdims=True); Yn/=np.linalg.norm(Yn,axis=1,keepdims=True)+1e-9
sim=np.array([float((Yn[i]*Yn[i+1]).sum()) for i in range(sec-1)])
print('percentiles',np.percentile(sim,[0,1,50,99,100]))
print('breaks',np.where(sim<0.5)[0])
```

**Expected:** sim ~= 1.0 inside looped sections; breaks cluster at section boundaries and at the unique payload insert.

### 5. Confirm distinct loops by spectral similarity

Compute average magnitude spectra of each section and cosine similarity; identical loops score ~1.0, different motifs score lower.

```python
import numpy as np
# for each section take a representative second, rfft, L2-normalize, dot-product matrix
# >0.98 = same loop; <0.8 = different content
```

**Expected:** Separates repeated cover loops from the unique insert.

### 6. Isolate the non-repeating insert

Extract the contiguous segment whose adjacent-second similarity is low and which does not recur elsewhere.

**Expected:** A short window (seconds to tens of seconds) containing the payload.

### 7. Transcribe the unique segment with local ASR

Resample to 16 kHz and run faster-whisper locally; no upload of challenge data.

```python
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
model=WhisperModel('small.en',device='cpu',compute_type='int8')
segs,_=model.transcribe(audio16k,language='en',beam_size=5,vad_filter=False,condition_on_previous_text=False)
print([s.text for s in segs])
```

**Expected:** Spoken tokens, often letters and 'underscore'/'open brace'/'close brace'.

### 8. Resolve ambiguous tokens with model voting

Re-run with base.en and medium.en; compare. Letters often surface as words (M vs am). Use semantics and isolated-token re-transcription.

**Expected:** Stable body transcription; ambiguous single tokens resolved by the larger model and sentence semantics.

### 9. Normalize to platform flag format

Map the artifact's spoken prefix to the competition's required prefix only when the platform mandates it; keep the body exactly as spoken.

**Expected:** Final flag in the required PREFIX{...} form with evidence timestamps.

## Placeholders to review

`MCP`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
