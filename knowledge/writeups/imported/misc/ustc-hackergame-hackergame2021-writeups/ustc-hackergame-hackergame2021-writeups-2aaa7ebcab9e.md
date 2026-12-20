# Fouriersolve

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C640682C42309A92`
> Repository: USTC-Hackergame/hackergame2021-writeups
> Original path: players/RickAstley/T28_Fourier/FourierSolve.ipynb
> Source: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/RickAstley/T28_Fourier/FourierSolve.ipynb
> License: custom/see LICENSE
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Public write-up for Fouriersolve.

## Concept

Reproduce the documented solution for Fouriersolve and recover the flag.

## Objective

Reproduce the documented solution for Fouriersolve and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```python
import numpy as np
from matplotlib import pyplot as plt
from PIL import Image, ImageSequence
import librosa
import soundfile as sf

img = Image.open('flag.gif')
frames = np.array([np.array(frame.copy().convert('RGB').getdata(),dtype=np.uint8).reshape(frame.size[1],frame.size[0],3) for frame in ImageSequence.Iterator(img)])
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```python
plt.imshow(frames[100])
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```python
num_freqs = 32
quantize = 2
min_db = -60
max_db = 30
fft_window_size = 2048
frame_step_size = 512
window_function_type = 'hann'
red_pixel = [255, 0, 0]
white_pixel = [255, 255, 255]
dblist = list(range(-60, 31, 2))
sample_rate = 22050
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```python
plt.imshow(frames[100][::2,::2,::1][:,1:64:2,:])
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```python
dmel = list()
for frame in frames:
    nframe = frame[::2,::2,::1][:,1:64:2,:]
    nflst  = list()
    for nfreq in range(32):
        nfsdb = np.sum([0 if np.sum(nframe[tdb][nfreq]) == 255*3 else 1 for tdb in range(46)])
        nfmdb = dblist[nfsdb]
        nflst.append(nfmdb)
    dmel.append(nflst)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```python
fmx = np.array([np.array(dframe).transpose() for dframe in dmel], dtype='float32').transpose()
```

## Source

- Repository: `USTC-Hackergame/hackergame2021-writeups`
- Path: `players/RickAstley/T28_Fourier/FourierSolve.ipynb`
- Commit: `080dd9779d857ac1f1483688c8b1892b038f6da2`
- URL: https://github.com/USTC-Hackergame/hackergame2021-writeups/blob/080dd9779d857ac1f1483688c8b1892b038f6da2/players/RickAstley/T28_Fourier/FourierSolve.ipynb

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
