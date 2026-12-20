# misc longrange

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-541A5926C991E708`
> Repository: pwning/public-writeup
> Original path: rwctf2023/misc_longrange/README.md
> Source: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/misc_longrange/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `general`
**Platform:** Rwctf 2023
**Difficulty:** 

## Description

Long Range was a misc challenge in Real World CTF 2023, worth 338 points with 8 solvers. We're given a 23MB wav file representing a captured RF signal. Metadata on the file indicates that it was captured by an Airspy Mini SDR with a center frequency of 500.5125 MHz and a bandwidth of 375 kHz. The file has two channels, representing the real and imaginary components of the captured complex signal. It sounds like a series of short bursts of noise separated by ~1 second of silence. By looking at the frequency plot in e.g. Adobe Audition or Audacity, we can see that the bursts actually consist of short, ~2ms linear frequency sweeps. We can use e.g. Python to plot the frequency in more detail (pl

## Concept

Long Range was a misc challenge in Real World CTF 2023, worth 338 points with 8 solvers. We're given a 23MB wav file representing a captured RF signal. Metadata on the file indicates that it was captured by an Airspy Mini SDR with a center frequency of 500.5125 MHz and a bandwidth of 375 kHz. The file has two channels, representing the real and imaginary components of the captured complex signal. It sounds like a series of short bursts of noise separated by ~1 second of silence. By looking at the frequency plot in e.g. Adobe Audition or Audacity, we can see that the bursts actually consist of short, ~2ms linear frequency sweeps. We can use e.g. Python to plot the frequency in more detail (pl

## Objective

Reproduce the documented solution for misc longrange and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- longrange
- longrange (command 2)

## Tools

python, file, audacity

## Phases

### analysis: longrange

Long Range was a misc challenge in Real World CTF 2023, worth 338 points with 8 solvers. We're given a 23MB wav file representing a captured RF signal. Metadata on the file indicates that it was captured by an Airspy Mini SDR with a center frequency of 500.5125 MHz and a bandwidth of 375 kHz. The file has two channels, representing the real and imaginary components of the captured complex signal. It sounds like a series of short bursts of noise separated by ~1 second of silence. By looking at th

```python
import numpy as np
import scipy.io.wavfile as wf
import matplotlib.pyplot as pp
import scipy.signal as ss

rate, data = wf.read("sig.wav")
data = data / 32768.0
data = data[:, 0] + 1j * data[:, 1]

valid = np.abs(data) > 0.015
dvalid = valid[1:] & valid[:-1]

freq = np.diff(np.angle(data)) * dvalid
freq[freq > np.pi] -= 2 * np.pi
freq[freq < -np.pi] += 2 * np.pi
pp.plot(freq, ".-")
pp.show(block=True)
```

**Expected:** shows us the following plot: The linear sweeps become much more obvious in this view.

### analysis: longrange (command 2)

Long Range was a misc challenge in Real World CTF 2023, worth 338 points with 8 solvers. We're given a 23MB wav file representing a captured RF signal. Metadata on the file indicates that it was captured by an Airspy Mini SDR with a center frequency of 500.5125 MHz and a bandwidth of 375 kHz. The file has two channels, representing the real and imaginary components of the captured complex signal. It sounds like a series of short bursts of noise separated by ~1 second of silence. By looking at th

Documented artifact:
08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 4e 31 70 57 65 6c 63 6f 6d 65 2c 20 42 65 20 41 20 52 57 43 54 46 65 72 21 20 72 77 63 74 66 7b 47 72 33 33 74 5f 46 72 30 6d 5f 4c 6f 52 34 5f 32 36 39 33 32 38 30 32 66 32 36 61 38 63 39 62 34 35 31 39 65 62 36 66 39 30 30 66 36 37 36 66 7d 83 c3
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc
 08 30 00 41 22 7d 23 9e 98 33 ba 22 6a
 08 30 00 41 6e 79 6f 6e 65 20 3f 8e dc

**Expected:** shows us the following plot: The linear sweeps become much more obvious in this view.

## Source

- Repository: `pwning/public-writeup`
- Path: `rwctf2023/misc_longrange/README.md`
- Commit: `f335f8e27289ab8cc74a0bb76006b4c852e37af5`
- URL: https://github.com/pwning/public-writeup/blob/f335f8e27289ab8cc74a0bb76006b4c852e37af5/rwctf2023/misc_longrange/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
