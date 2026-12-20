# Static Between Stations - CTF Writeup

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8C8DE02327F0E963`
> Repository: DHRUV-MULANI/zero-trace-ctf-writeups
> Original path: Static_between_stations/Static_Between_Stations_Writeup.md
> Source: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Static_between_stations/Static_Between_Stations_Writeup.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: crypto

**Category:** `crypto`
**Subcategory:** `xor`
**Platform:** Unknown
**Difficulty:** 

## Description

"Static Between Stations" is a multi-stage audio steganography challenge disguised as a noisy pirate radio recording. The challenge flavor text notes that listeners heard "static and a few beeps", but "nobody noticed that the speakers were playing two different broadcasts". Solving the challenge required: 1. Isolating the stereo difference signal $D(t) = \{2}$ to reveal the second broadcast. 2. Generating a spectrogram of $D(t)$ in the 16.4 kHz – 19.1 kHz region to read the visual text STATIC (the encryption key). 3. Decoding a sequence of 74 DTMF tones in the main audio (22.0 s – 36.7 s) using Goertzel / FFT filtering. 4. Mapping the DTMF symbols to hexadecimal nibbles (* $\to$ E, # $\to$ F) and XORing the resulting 37 bytes with the repeating key STATIC. Final Flag:

## Concept

Reproduce the documented solution for Static Between Stations - CTF Writeup and recover the flag.

## Objective

Reproduce the documented solution for Static Between Stations - CTF Writeup and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 3/4 snippets parsed; none executed.

## Indicators

- 3. The Failed Attempts & Pivots
- Breakthrough 2: DTMF Stream Decoding
- Breakthrough 3: Key Schedule & Decryption
- Breakthrough 3: Key Schedule & Decryption (command 2)

## Tools

python, file

## Phases

### lateral_movement: 3. The Failed Attempts & Pivots

Perform the documented 3. The Failed Attempts & Pivots step.

Documented artifact:
flowchart TD
    A["Stereo Difference Signal L - R"] --> B["Active Band at 16.5 - 19.1 kHz"]
    B --> C["Hypothesis 1: LSB / USB Demodulation"]
    C --> D["Speech-to-Text (Whisper / Vosk)"]
    D -->|Failure: Hallucinations / Noise| E["Pivot: Spectrogram Waterfall"]
    E --> F["Discovered Visual Text: 'STATIC'"]
    
    G["Main Audio Beeps at 22.0 - 36.7s"] --> H["DTMF 16-Key Detection"]
    H --> I["Decoded 74 DTMF Tones"]
    I --> J["Hypothesis 2: Direct Hex Decoding"]
    J -->|Failure: Non-printable bytes| K["Pivot: Known Plaintext Attack with <REDACTED_FLAG>"]
    
    F --> L["XOR Key: STATIC"]
    K --> L
    L --> M["Flag Recovered: "]

### exploitation: Breakthrough 2: DTMF Stream Decoding

Using the Goertzel algorithm and FFT peak ratio filtering on the low frequencies (697, 770, 852, 941 Hz) and high frequencies (1209, 1336, 1477, 1633 Hz), we isolated every tone. Tone duration: Exactly 160 ms per symbol. Total count: 74 symbols. Sequence:

**Expected:** 1 B 3 5 2 2 3 # 0 A 1 7 1 5 2 # 3 2 2 0 7 D 3 7 6 2 3 7 1 * 3 6 7 A 3 7 2 4 6 7 7 2 3 A 1 6 3 0 2 7 6 0 3 5 6 5 7 9 2 D 2 0 0 B 7 6 3 2 7 A 2 2 2 *

### exploitation: Breakthrough 3: Key Schedule & Decryption

In DTMF telephony mapping to 4-bit nibbles (hexadecimal $0\text{--}\text{F}$): 0 through 9 $\to$ 0 through 9 A through D $\to$ A through D $\to$ E $\to$ F Replacing * with E and # with F produces the 74-character hex string: Knowing that the flag begins with <REDACTED_FLAG>

```python
raw_bytes = bytes.fromhex("1b35223f0a17152f32207d3762371e367a372467723a163027603565792d200b76327a222e")
```

**Expected:** 1b35223f0a17152f32207d3762371e367a372467723a163027603565792d200b76327a222e

### exploitation: Breakthrough 3: Key Schedule & Decryption (command 2)

In DTMF telephony mapping to 4-bit nibbles (hexadecimal $0\text{--}\text{F}$): 0 through 9 $\to$ 0 through 9 A through D $\to$ A through D $\to$ E $\to$ F Replacing * with E and # with F produces the 74-character hex string: Knowing that the flag begins with <REDACTED_FLAG>

```python
known_prefix = b"<REDACTED_FLAG>"
key_leak = bytes([c ^ p for c, p in zip(raw_bytes[:8], known_prefix)])
# key_leak == b"STATICST"
```

**Expected:** 1b35223f0a17152f32207d3762371e367a372467723a163027603565792d200b76327a222e

### flag_recovery: 5. Flag Decryption

Applying XOR decryption across the entire 37 bytes: Output:

```python
key = b"STATIC"
flag = bytes([b ^ key[i % len(key)] for i, b in enumerate(raw_bytes)])
print(flag.decode("utf-8"))
```

### exploitation: 6. Complete Solution Script

Perform the documented 6. Complete Solution Script step.

```python
#!/usr/bin/env python3
import wave
import numpy as np

WAV_PATH = "broadcast.wav"

# 1. Read audio file
with wave.open(WAV_PATH, "rb") as w:
    fr = w.getframerate()
    n_frames = w.getnframes()
    raw = w.readframes(n_frames)

audio_stereo = np.frombuffer(raw, dtype=np.int16).reshape(-1, 2)
audio_mono = audio_stereo[:, 0].astype(float)

# 2. DTMF Frequencies and Keypad Map
LOW_FREQS = [697, 770, 852, 941]
HIGH_FREQS = [1209, 1336, 1477, 1633]
DTMF_MAP = {
    (697, 1209): "1", (697, 1336): "2", (697, 1477): "3", (697, 1633): "A",
    (770, 1209): "4", (770, 1336): "5", (770, 1477): "6", (770, 1633): "B",
    (852, 1209): "7", (852, 1336): "8", (852, 1477): "9", (852, 1633): "C",
    (941, 1209): "*", (941, 1336): "0", (941, 1477): "#", (941, 1633): "D"
}

def goertzel(samples, freq, rate):
    k = int(0.5 + len(samples) * freq / rate)
    w = 2 * np.pi * k / len(samples)
    c = 2 * np.cos(w)
    s0, s1, s2 = 0.0, 0.0, 0.0
    for x in samples:
        s0 = x + c * s1 - s2
        s2 = s1
        s1 = s0
    return s1**2 + s2**2 - c * s1 * s2

# 3. Decode DTMF Stream (21.5s to 37.0s)
win_len = int(0.08 * fr)
hop = int(0.04 * fr)
t_start, t_end = 21.5, 37.0
n_hops = int((t_end - t_start) * fr / hop)

tokens = []
for i in range(n_hops):
    t0 = t_start + i * hop / fr
    idx = int(t0 * fr)
    chunk = audio_mono[idx : idx + win_len]
    if len(chunk)  5e6 and 
        sort_l[-1] / (sort_l[-2] + 1e-9) > 4.0 and 
        sort_h[-1] / (sort_h[-2] + 1e-9) > 4.0):
        tokens.append(DTMF_MAP[(LOW_FREQS[best_l], HIGH_FREQS[best_h])])
    else:
        tokens.append(None)

# Collapse consecutive frames
dtmf_chars = []
prev = None
count = 0
for tok in tokens:
    if tok != prev:
        if prev is not None and count >= 2:
            dtmf_chars.append(prev)
        prev = tok
        count = 1
    else:
        count += 1
if prev is not None and count >= 2:
    dtmf_chars.append(prev)

dtmf_str = "".join(dtmf_chars)

# 4. Map DTMF to Hex Bytes
hex_str = dtmf_str.replace("*", "E").replace("#", "F")
ciphertext = bytes.fromhex(hex_str)

# 5. Decrypt using Key "STATIC"
key = b"STATIC"
flag = bytes([b ^ key[i % len(key)] for i, b in enumerate(ciphertext)])

print(f"Decoded DTMF String : {dtmf_str}")
print(f"Recovered Flag      : {flag.decode('utf-8')}")
```

## Lessons Learned

- Stereo Analysis in Audio Stego: When given hints about "Mono" or "Speakers", always check both mid $(L+R)$ and side $(L-R)$ channels.
- Audio Demodulation vs. Spectrogram: High-frequency combs spaced evenly (e.g. 125 Hz) often represent vertical pixel slices of a visual spectrogram rather than voice modulation.
- Cryptographic Chaining: CTF authors frequently hide the ciphertext in the prominent audio features (DTMF) and the decryption key in subtle steganographic artifacts (difference spectrogram).

## Source

- Repository: `DHRUV-MULANI/zero-trace-ctf-writeups`
- Path: `Static_between_stations/Static_Between_Stations_Writeup.md`
- Commit: `1d1ac62c4855690109197871d1eea9d5e4b35b71`
- URL: https://github.com/DHRUV-MULANI/zero-trace-ctf-writeups/blob/1d1ac62c4855690109197871d1eea9d5e4b35b71/Static_between_stations/Static_Between_Stations_Writeup.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
