# album cover

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0AF4ACD7CD217612`
> Repository: TJCSec/tjctf-2025-challenges
> Original path: forensics/album-cover/solve.py
> Source: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/forensics/album-cover/solve.py
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Tjctf 2025 Challenges
**Difficulty:** 

## Description

put the resulting wav file into a spectrogram for the flag

## Concept

put the resulting wav file into a spectrogram for the flag

## Objective

Use the documented album cover script when the same challenge pattern appears.

## Validation Notes

Script was parsed but not executed. Dynamic validation requires an authorized challenge environment.

## Indicators

- album cover
- forensics

## Tools

file, numpy

## Phases

### analysis: Review the documented script

put the resulting wav file into a spectrogram for the flag

**Expected:** The script's inputs and assumptions match the target.

### exploitation: album cover

Run the documented album cover script with challenge-specific values.

```python
from PIL import Image
import numpy as np
import wave
img = Image.open('albumcover.png').convert('L')
img = np.array(img).astype(np.float32)
img = img / 255 * 65535 - 32768
audio = img.astype(np.int16).flatten()
with wave.open('restore.wav', 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(44100) # to match square
    w.writeframes(audio.tobytes())

# put the resulting wav file into a spectrogram for the flag
```

**Expected:** The script produces the documented output or exploit result.

## Source

- Repository: `TJCSec/tjctf-2025-challenges`
- Path: `forensics/album-cover/solve.py`
- Commit: `1dac2f95c76973c01d6931753334cbc63e2aeaef`
- URL: https://github.com/TJCSec/tjctf-2025-challenges/blob/1dac2f95c76973c01d6931753334cbc63e2aeaef/forensics/album-cover/solve.py

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
