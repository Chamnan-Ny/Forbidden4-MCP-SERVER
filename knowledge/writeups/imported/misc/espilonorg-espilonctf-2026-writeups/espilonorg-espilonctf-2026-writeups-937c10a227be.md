# Accela Signal

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6522A5FFCE0C04AF`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Misc/Accela_Signal/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Misc/Accela_Signal/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** hard

## Description

During the KIDS experiment, Tachibana Labs deployed a covert LoRa-like mesh network throughout the hospital infrastructure. Code-named "Accela Signal", these transmissions use Chirp Spread Spectrum modulation to carry data fragments below the detection threshold of conventional receivers. Your NAVI has intercepted the baseband IQ stream from one of these nodes. The signal contains chirp-modulated frames with encoded data. Analyze the modulation, demodulate the chirps, decode the protocol, and extract the hidden message. Hint: The stream banner tells you the basics. The rest is signal processing. IQ Stream: tcp/:9002 Format: <REDACTED_FLAG>

## Concept

During the KIDS experiment, Tachibana Labs deployed a covert LoRa-like mesh network throughout the hospital infrastructure. Code-named "Accela Signal", these transmissions use Chirp Spread Spectrum modulation to carry data fragments below the detection threshold of conventional receivers. Your NAVI has intercepted the baseband IQ stream from one of these nodes. The signal contains chirp-modulated frames with encoded data. Analyze the modulation, demodulate the chirps, decode the protocol, and extract the hidden message. Hint: The stream banner tells you the basics. The rest is signal processing. IQ Stream: tcp/:9002 Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Accela Signal and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Capture and read the banner
- Step 1 — Capture and read the banner (command 2)
- Step 5 — Detect frames
- Step 7 — Parse frame payload and decrypt

## Tools

netcat, python, git

## Phases

### analysis: Step 1 — Capture and read the banner

First bytes are a text banner before the binary IQ data:

```bash
nc  9002 > capture.raw
```

### analysis: Step 1 — Capture and read the banner (command 2)

First bytes are a text banner before the binary IQ data:

Documented artifact:
IQ baseband, 8000 sps, int16 LE interleaved
Chirp Spread Spectrum detected. N=128.

### analysis: Step 5 — Detect frames

Frame structure: Scan the IQ stream for runs of 8 consecutive symbols decoding to 0.

**Expected:** [Preamble: 8x symbol 0] [Sync: 2x downchirp] [Header: 1 symbol = length] [Payload: L symbols]

### exploitation: Step 7 — Parse frame payload and decrypt

Payload format: [type:1] [data:L] [crc16:2] Type 0x01 = beacon (cleartext ASCII, for verification) Type 0x02 = data frame (XOR-encrypted flag)

```python
import crcmod

crc16_fn = crcmod.predefined.mkCrcFun('crc-ccitt-false')

for frame_type, data, crc in decoded_frames:
    if crc16_fn(bytes([frame_type]) + data) != crc:
        continue  # invalid frame

    if frame_type == 0x02:
        key = b"L41N"
        flag = bytes(b ^ key[i % 4] for i, b in enumerate(data))
        print(flag.rstrip(b'\x00').decode())
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Misc/Accela_Signal/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Misc/Accela_Signal/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
