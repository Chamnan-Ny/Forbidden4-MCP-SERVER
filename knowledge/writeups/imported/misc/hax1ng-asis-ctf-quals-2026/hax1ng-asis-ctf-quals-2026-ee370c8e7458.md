# Grey Line

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C714BA595D3347D5`
> Repository: hax1ng/ASIS-CTF-Quals-2026
> Original path: hardware/grey-line/README.md
> Source: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/hardware/grey-line/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `scripting`
**Platform:** Unknown
**Difficulty:** 

## Description

We are given a small ARM Cortex-M firmware image (modem.bin) and a 15-minute WAV recording (capture.wav, 16-bit mono PCM, 12000 samples/s, 900 seconds). The firmware is a custom radio *modem transmitter*. It normally beacons a default station ID UNPROVISIONED-00000000 (exactly 22 bytes). The recorded device was provisioned with the flag as its ID, so the flag has to be demodulated out of the capture. The recording contains ordinary contest-style radio messages, but that visible contest log is a decoy. The real payload rides a covert sub-hertz frequency offset on top of each frame.

## Concept

Reproduce the documented solution for Grey Line and recover the flag.

## Objective

Reproduce the documented solution for Grey Line and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Exploitation

## Tools

python, file

## Phases

### exploitation: Exploitation

The solve is a pipeline of the reversed DSP: 1. recover_match.py — slides Costas correlators (built from the firmware's Gaussian pulse-shaping tables at 0x0800274a) across the file to lock every frame's coarse base, start offset and Costas row. 2. full_recover.py — full inverse of the visible FSK chain (Viterbi decode of the tail-biting convolutional code, CRC-14 check, interleaver, Gray map), recovering the contest message + serial per frame, plus a per-frame carrier estimate. This gives the or

```python
bits = []
for v in values:
    bits += [(v >> 2) & 1, (v >> 1) & 1, v & 1]
decoded = bytearray()
for pos in range(0, 176, 8):
    decoded.append(sum(bits[pos + i] << i for i in range(8)))
```

**Expected:** 4 0 5 4 5 2 2 2 6 2 5 5 7 3 4 6 2 3 5 4
6 2 3 6 1 5 5 0 6 1 6 6 6 3 1 7 5 0 4 6
0 3 0 0 7 0 1 6 1 5 5 4 6 1 1 6 5 7 5 1

## Lessons Learned

- The obvious contest messages were a decoy; the tiny sub-hertz carrier offset
- Reversing the firmware supplied nearly every DSP constant (Costas rows, pulse
- A very precise measurement can still be *wrong* if its model is wrong — the
- A tiny 4-bit checksum was enough to pin the exact leetspeak spelling instead of

## Source

- Repository: `hax1ng/ASIS-CTF-Quals-2026`
- Path: `hardware/grey-line/README.md`
- Commit: `6fbef758995349449251592772d5605ed40b7da5`
- URL: https://github.com/hax1ng/ASIS-CTF-Quals-2026/blob/6fbef758995349449251592772d5605ed40b7da5/hardware/grey-line/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
