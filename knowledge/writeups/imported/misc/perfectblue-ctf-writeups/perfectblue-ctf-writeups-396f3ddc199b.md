# Power-Level

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-0831FA72F7C3B316`
> Repository: perfectblue/ctf-writeups
> Original path: 2022/Hack-A-Sat-Quals-2022/power-level/README.md
> Source: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/Hack-A-Sat-Quals-2022/power-level/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** 2022
**Difficulty:** 

## Description

This was a signal analysis challenge in which we are given IQ samples. The task was to compute the signal and noise power from this data.

## Concept

This was a signal analysis challenge in which we are given IQ samples. The task was to compute the signal and noise power from this data.

## Objective

Reproduce the documented solution for Power-Level and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

file

## Phases

### exploitation: Solution

Load the 32bit little-endian IQ samples (format was learned by eye-balling the data file in a hex editor): Find the frequency by taking an FFT of the entire signal, and picking the bin with largest amplitude: Get signal and noise power from the same FFT:

Documented artifact:
sig = np.fromfile(sys.argv[1], dtype=np.complex64)
FS = 100000 # samplerate

### exploitation: Solution (command 2)

Load the 32bit little-endian IQ samples (format was learned by eye-balling the data file in a hex editor): Find the frequency by taking an FFT of the entire signal, and picking the bin with largest amplitude: Get signal and noise power from the same FFT:

Documented artifact:
fa = np.abs(np.fft.fft(sig))
freq_bin = np.argmax(fa)
freq = freq_bin / sig.shape[0] * FS
print('Freq:', freq)

### exploitation: Solution (command 3)

Load the 32bit little-endian IQ samples (format was learned by eye-balling the data file in a hex editor): Find the frequency by taking an FFT of the entire signal, and picking the bin with largest amplitude: Get signal and noise power from the same FFT:

Documented artifact:
spow = fa[freq_bin] * fa[freq_bin]
npow = np.sum(fa * fa) - spow

snr = spow / npow
snr_db = dB(snr)
print('SNR', snr_db)

## Source

- Repository: `perfectblue/ctf-writeups`
- Path: `2022/Hack-A-Sat-Quals-2022/power-level/README.md`
- Commit: `db9b964bf35c210567ea508383e91a9c423adaee`
- URL: https://github.com/perfectblue/ctf-writeups/blob/db9b964bf35c210567ea508383e91a9c423adaee/2022/Hack-A-Sat-Quals-2022/power-level/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
