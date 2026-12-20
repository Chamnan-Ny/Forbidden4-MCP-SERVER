# TJCTF 2025 [FOR]+[MISC] - HackMD

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-05E7D906D1B6E6A1`
> Repository: url/hackmd-io-94e1a710c2
> Original path: https://hackmd.io/@fr4nk/H1x1hIQ7gg
> Source: https://hackmd.io/@fr4nk/H1x1hIQ7gg
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Binwalk ra: Giải nén với pass đã cho: Flag: <REDACTED_FLAG>

## Concept

Binwalk ra: Giải nén với pass đã cho: Flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for TJCTF 2025 [FOR]+[MISC] - HackMD and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. forensics/footprint
- 4. forensics/album-cover

## Tools

python, file, binwalk, zsteg

## Phases

### recon: 3. forensics/footprint

https://github.com/gehaxelt/Python-dsstore Decode từng dòng thì có được 2 part flag ở:

Documented artifact:
aXNfdXNlZnVsP30gICAgIA -> is_useful?} 
b-PeUWwmlHzmh613ikEFWw -> None
b0HMxEHbs7pA9uHtxRPPTQ -> None
Bg9XKyNnYRSpUIYeK_2knA -> None
CE4CzpPMjNHuYeLi2dLNHg -> None
CPyvVdX_ynvUTdxXWYr7Mw -> None
D0FvxLGtoba2wKJQQEjUKA -> None
D3LWCMzIQyc12SQUw5uDnw -> None
DFhc0ROB762T-pZvtdPFqA -> None
dGpjdGZ7ZHNfc3RvcmVfIA -> <REDACTED_FLAG>

### analysis: 4. forensics/album-cover

import wave from PIL import Image import numpy as np sample_rate = 44100 with wave.open('flag.wav', 'rb') as w: frames = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16) print(w.getnframes()) sampwidth = w.getsampwidth() # 2 nchannels = w.getnchannels() # 1 w.close() arr = np.array(frames) img = arr.reshape((441, 444)) img = (img + 32767) / 65535 * 255 img = img.astype(np.uint8) img = Image.fromarray(img) img = img.convert('L') img.save('albumcover.png') from PIL import Image import w

**Expected:** Solve script:

## Source

- Repository: `url/hackmd-io-94e1a710c2`
- Path: `https://hackmd.io/@fr4nk/H1x1hIQ7gg`
- Commit: ``
- URL: https://hackmd.io/@fr4nk/H1x1hIQ7gg

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
