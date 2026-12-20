# Audio Loop/Periodicity Triage to Isolate a Spoken Hidden Flag

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E5E66B02D0900325`
> Repository: local
> Original path: 
> Source: 
> License: project MIT
> Validation: partially_verified
> Verification: tested
> Category: forensics

**Category:** `forensics`
**Subcategory:** `audio_steganography`
**Platform:** Generic CTF
**Difficulty:** medium

## Description

Long audio files (tens of minutes) are often a short clip looped thousands of times to look like music or padding. The payload is usually a single non-repeating insert (speech, tones, or a different motif). Detect literal repetition with per-second normalized cross-correlation, map the loop breaks, isolate the only unique segment, then transcribe it with local ASR. Works on CBR MP3 where spectrogram text and LSB methods fail.

## Concept

Find the hidden message in a long audio artifact by locating non-repeating segments and transcribing them.

## Objective

Find the hidden message in a long audio artifact by locating non-repeating segments and transcribing them.

## Validation Notes

Validated end-to-end on a 34-minute CBR MP3 forensics challenge: periodicity scan found a single 17 s non-looping insert; local ASR recovered a dictated flag. Live flag intentionally not stored. Loop breaks at 64/512/576/1024/1088/1536 s; insert transcribed across four Whisper model sizes.

## Indicators

- audio duration is many minutes but file looks like a simple loop
- consecutive seconds are near-identical (diff RMS about -50 dB or lower)
- spectral cosine similarity near 1.0 across distant sections
- one short passage breaks the repetition pattern
- spoken letters/words with 'underscore' separators

## Tools

mpg123, python3, numpy, scipy, faster-whisper, steganography-mcp

## Phases

### analysis: Hash and triage the container

Record custody hash and identify format, bitrate, duration, encoder metadata.

```bash
sha256sum challenge.mp3 && file challenge.mp3 && exiftool challenge.mp3 | head -40
```

**Expected:** CBR MP3, duration and encoder identified; ID3 block noted for later.

### analysis: Rule out container-level hiding

Run MP3 structural checks before touching the signal: trailing data, frame gaps, padding anomalies, ID3 padding.

```bash
steganography MCP: mp3_detect / mp3_structure / mp3_padding / mp3_sample_analysis
```

**Expected:** No appended data, no inter-frame gaps, no abnormal padding => payload is in the audio signal, not the container.

**Fallback:** If trailing data or ID3 payload exists, carve it first.

### analysis: Decode to PCM

Decode the whole file to WAV for signal analysis.

```bash
mpg123 -q -w /tmp/audio.wav challenge.mp3
```

**Expected:** Complete PCM decode; check channel correlation (dual-mono is common).

### analysis: Per-second periodicity scan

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

### analysis: Confirm distinct loops by spectral similarity

Compute average magnitude spectra of each section and cosine similarity; identical loops score ~1.0, different motifs score lower.

```python
import numpy as np
# for each section take a representative second, rfft, L2-normalize, dot-product matrix
# >0.98 = same loop; <0.8 = different content
```

**Expected:** Separates repeated cover loops from the unique insert.

### analysis: Isolate the non-repeating insert

Extract the contiguous segment whose adjacent-second similarity is low and which does not recur elsewhere.

**Expected:** A short window (seconds to tens of seconds) containing the payload.

### exploitation: Transcribe the unique segment with local ASR

Resample to 16 kHz and run faster-whisper locally; no upload of challenge data.

```python
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
model=WhisperModel('small.en',device='cpu',compute_type='int8')
segs,_=model.transcribe(audio16k,language='en',beam_size=5,vad_filter=False,condition_on_previous_text=False)
print([s.text for s in segs])
```

**Expected:** Spoken tokens, often letters and 'underscore'/'open brace'/'close brace'.

**Fallback:** If ASR is unavailable, render a narrowband spectrogram and read formant/letter shapes manually.

### verification: Resolve ambiguous tokens with model voting

Re-run with base.en and medium.en; compare. Letters often surface as words (M vs am). Use semantics and isolated-token re-transcription.

**Expected:** Stable body transcription; ambiguous single tokens resolved by the larger model and sentence semantics.

### reporting: Normalize to platform flag format

Map the artifact's spoken prefix to the competition's required prefix only when the platform mandates it; keep the body exactly as spoken.

**Expected:** Final flag in the required PREFIX{...} form with evidence timestamps.

## Lessons Learned

- Minutes-long audio can be a 1-2 second loop repeated; measure diff RMS between consecutive seconds to prove literal repetition.
- The payload is usually the only segment that breaks the loop; compute the similarity map before any spectrogram work.
- Spectrogram-only methods miss plain speech payloads; run ASR on unique segments.
- Whisper confuses spelled letters with words; use cross-model voting plus sentence semantics (letter M vs word am).
- CBR 192 kbps MP3 preserves speech well enough for ASR; mpg123 decoding is sufficient.

## Source

- Repository: `local`
- Path: ``
- Commit: ``
- URL: 

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
