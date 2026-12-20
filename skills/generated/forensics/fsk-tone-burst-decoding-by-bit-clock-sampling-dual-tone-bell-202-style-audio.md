---
id: fsk-tone-burst-decoding-by-bit-clock-sampling-dual-tone-bell-202-style-audio
name: FSK tone-burst decoding by bit-clock sampling (dual-tone Bell-202 style audio)
description: An audio file is a continuous FSK carrier that switches between two exact tones (for example the 1200/2200 Hz Bell-202 pair). Each bit is held for a fixed bit period, so consecutive equal bits merge into tone bursts whose lengths are integer multiples of that period. Recover the bit period from the burst-duration quantum, sample the tone at each bit slot, and decode the resulting bitstream as ASCII.
category: forensics
triggers: [wav described as noise but the spectrogram shows two clean t, 1200 hz and 2200 hz carriers bell 202 caller-id aprs tone pa, tone bursts whose lengths are integer multiples of a common , high autocorrelation at a fixed lag, fsk, tone-burst, decoding, bit-clock, sampling, dual-tone]
tools: [python3, numpy]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 50
network: false
validation: tested
source_playbook: audio-fsk-tone-burst-bitclock-decode
source_type: technique
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: tested
optional_tools: [scipy, audacity]
---
# FSK tone-burst decoding by bit-clock sampling (dual-tone Bell-202 style audio)

> Converted from a technique playbook. **Draft:** review the commands and
> replace challenge-specific values before setting `auto: true` and
> `trusted: true`.

**Source:** `audio-fsk-tone-burst-bitclock-decode.json` (`TECH-B0F76E84E42047C6`)
**Source validation:** `tested`

## When to use

- WAV described as noise but the spectrogram shows two clean tones
- 1200 Hz and 2200 Hz carriers (Bell 202 / caller-ID / APRS tone pair)
- tone bursts whose lengths are integer multiples of a common unit
- high autocorrelation at a fixed lag

## Steps

### 1. Find the two carrier tones

Compute a short-time spectrum and rank persistent narrowband peaks. Two stable tones with sharp on/off or switching behaviour indicate FSK rather than hidden spectrogram text.

```python
import wave, numpy as np
from scipy.signal import stft
w = wave.open('audio.wav', 'rb')
x = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(float)
fs = w.getframerate(); w.close()
f, t, S = stft(x, fs=fs, nperseg=2048, noverlap=1024)
band = (f > 100) & (f < fs / 2)
power = S[band].mean(axis=1)
idx = np.argsort(power)[-10:][::-1]
print([(round(float(f[band][i]), 1), round(float(power[i]), 1)) for i in idx])
```

**Expected:** Two dominant, precisely spaced tones (for example ~1200 Hz and ~2200 Hz).

### 2. Derive the bit period from burst durations

Classify each short frame as tone A, tone B, or silence. Run-length encode and measure burst durations. The smallest common quantum is the bit period; consecutive equal bits appear as one burst, so durations must be integer multiples of it.

```python
from math import gcd
# d = list of burst durations in seconds, measured from the classifier
# Example: d = [0.15, 0.30, 0.15, 0.60, ...]
scaled = [round(v / 0.005) for v in d]          # 5 ms resolution
q = scaled[0]
for v in scaled[1:]:
    q = gcd(q, v)
unit = q * 0.005
units = [round(v / unit) for v in d]
print('unit=', unit, 'burst units=', units, 'total bits=', sum(units))
```

**Expected:** A clean unit such as 0.15 s, integer burst lengths, and total_bits = total_samples / (fs * unit) exactly.

### 3. Sample each bit slot and decode ASCII

For every bit slot, estimate the dominant frequency with a zero-crossing count (independent of the STFT classifier), map tone A to 0 and tone B to 1, then try both polarities and both bit orders. Group 8 bits per byte and keep the mapping that yields printable text with the expected prefix.

```python
import wave, numpy as np
w = wave.open('audio.wav', 'rb')
x = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(float)
fs = w.getframerate(); w.close()
unit = 0.15                      # discovered bit period (s)
f0, f1 = 1200.0, 2200.0          # discovered tones (Hz)
spb = fs * unit
nbits = round(len(x) / spb)
assert abs(len(x) - nbits * spb) < 1
bits = []
for i in range(nbits):
    seg = x[int(i * spb):int((i + 1) * spb)]
    seg = seg - seg.mean()
    fzc = np.count_nonzero(np.diff(np.signbit(seg))) / (2 * unit)
    bits.append(0 if fzc < (f0 + f1) / 2 else 1)
for invert in (False, True):
    b = [v ^ int(invert) for v in bits]
    for order in ('msb', 'lsb'):
        out = bytearray()
        for i in range(0, len(b) - 7, 8):
            chunk = b[i:i+8]
            if order == 'lsb':
                chunk = chunk[::-1]
            out.append(int(''.join(map(str, chunk)), 2))
        txt = ''.join(chr(c) if 32 <= c < 127 else '.' for c in out)
        if sum(c.isprintable() for c in txt) > 0.8 * len(txt):
            print('invert=', invert, 'order=', order, txt)
```

**Expected:** A fully printable string containing the flag format prefix, for example PREFIX{placeholder_body}.

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
