# Accela Signal -- Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-07B1D1033E528ACC`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Misc/Accela_Signal/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Misc/Accela_Signal/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** 

## Description

A LoRa-like Chirp Spread Spectrum (CSS) IQ stream containing two types of frames: beacon (cleartext) and data (XOR-encrypted flag). Players must implement CSS demodulation from scratch to decode the frames.

## Concept

A LoRa-like Chirp Spread Spectrum (CSS) IQ stream containing two types of frames: beacon (cleartext) and data (XOR-encrypted flag). Players must implement CSS demodulation from scratch to decode the frames.

## Objective

Reproduce the documented solution for Accela Signal -- Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Capture IQ Stream
- 5. Detect Frames
- 6. Gray Decoding
- 9. Decrypt Flag

## Tools

netcat, python

## Phases

### analysis: 1. Capture IQ Stream

Connect to TCP port 9002. A text banner appears first, followed by raw IQ data. The banner tells you: IQ baseband, 8000 sps, int16 LE interleaved.

```bash
nc HOST 9002 > capture.raw
# Or use the solve script
```

### analysis: 5. Detect Frames

Frame structure: Preamble: 8 consecutive chirps all decoding to symbol 0 Sync: 2 downchirps (conjugate of upchirps) Header: 1 symbol = payload length in bytes (Gray-coded) Payload: L symbols encoding the data bytes

**Expected:** [Preamble: 8× symbol 0] [Sync: 2× downchirp] [Header: 1 symbol] [Payload: L symbols]

### exploitation: 6. Gray Decoding

Symbol values are Gray-coded (like real LoRa). After finding the FFT peak bin, apply inverse Gray code:

```python
def gray_decode(val):
    mask = val
    while mask:
        mask >>= 1
        val ^= mask
    return val
```

### flag_recovery: 9. Decrypt Flag

The data frame's content is XOR'd with the repeating key "L41N" (4 bytes).

```python
xor_key = b"L41N"
flag = bytes(b ^ xor_key[i % 4] for i, b in enumerate(encrypted_data))
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Misc/Accela_Signal/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Misc/Accela_Signal/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
