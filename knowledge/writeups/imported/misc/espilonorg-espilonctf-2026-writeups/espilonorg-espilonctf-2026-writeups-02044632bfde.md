# Signal Tap Lain

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6AB1C2F11E36C681`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Signal_Tap_Lain/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Signal_Tap_Lain/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** medium

## Description

A debug probe is capturing signals from Lain's NAVI. Three channels are being recorded, but what protocol is in use? Signal Tap: tcp/:3800 Capture the data, identify the protocol, and decode the message. Format: ESPILON{...}

## Concept

Logic analysis: Reading digital waveforms and identifying protocols from timing patterns UART 8N1: Start bit (HIGH→LOW), 8 data bits LSB-first, no parity bit, 1 stop bit (HIGH) Baud rate detection: The shortest pulse width in the signal equals one bit period Signal separation: Channel 0 is a reference clock, channel 1 carries data, channel 2 is noise; only ch1 has meaningful transitions

## Objective

Reproduce the documented solution for Signal Tap Lain and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Connect and capture
- Step 2 — Get metadata
- Step 4 — Calculate baud rate
- Step 5 — Decode UART 8N1

## Tools

netcat, python, git

## Phases

### analysis: Step 1 — Connect and capture

Wait for --- END OF CAPTURE --- then press Ctrl+C.

```bash
nc  3800 > capture.csv
```

### analysis: Step 2 — Get metadata

Connect again and issue: Output:

Documented artifact:
Channels: 3
  ch0: reference clock (always HIGH)
  ch1: data line
  ch2: noise channel
Sample rate: 1 MHz

**Expected:** info

### analysis: Step 4 — Calculate baud rate

Measure the minimum pulse width in the ch1 column: A 10-bit UART frame (1 start + 8 data + 1 stop) = ~1041.67 μs.

Documented artifact:
Bit period ≈ 104.17 μs
Baud rate = 1 / 0.00010417 ≈ 9600 baud

### exploitation: Step 5 — Decode UART 8N1

The decoded message contains the flag repeated three times.

```python
import csv

# Load capture
with open("capture.csv") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

timestamps = [float(r["timestamp_us"]) for r in rows]
ch1 = [int(r["ch1"]) for r in rows]

BIT_PERIOD = 104.17  # microseconds at 9600 baud
chars = []
i = 0
while i < len(ch1) - 1:
    # Find start bit (falling edge: HIGH → LOW)
    if ch1[i] == 1 and ch1[i+1] == 0:
        start_time = timestamps[i+1]
        # Sample 8 data bits at center of each bit period
        bits = []
        for b in range(8):
            sample_time = start_time + BIT_PERIOD * (1.5 + b)
            # Find closest sample
            j = min(range(len(timestamps)),
                    key=lambda k: abs(timestamps[k] - sample_time))
            bits.append(ch1[j])
        # LSB first
        byte = int("".join(map(str, reversed(bits))), 2)
        if 32 <= byte <= 126:
            chars.append(chr(byte))
        i += int(BIT_PERIOD * 10 / (timestamps[1] - timestamps[0]))
    else:
        i += 1

print("".join(chars))
```

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Signal_Tap_Lain/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Signal_Tap_Lain/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
