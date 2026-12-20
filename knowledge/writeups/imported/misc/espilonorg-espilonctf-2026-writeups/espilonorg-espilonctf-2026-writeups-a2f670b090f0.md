# Signal Tap Lain — Solution

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-77EE6C2C2BEA89DC`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: Hardware/Signal_Tap_Lain/solve/solve.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Signal_Tap_Lain/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

A logic analyzer capture is streamed with 3 channels. Channel 1 (ch1) contains UART data at 9600 baud, 8N1 format. The player must identify the protocol from signal timing and decode the ASCII message.

## Concept

Logic analysis: Reading digital signals and identifying protocols from timing patterns UART 8N1: Universal Asynchronous Receiver/Transmitter — start bit, 8 data bits LSB-first, no parity, 1 stop bit Baud rate detection: Measuring the shortest pulse width gives the bit period → baud rate Signal separation: In a multi-channel capture, identifying which channel carries useful data

## Objective

Reproduce the documented solution for Signal Tap Lain — Solution and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Steps

## Tools

netcat

## Phases

### analysis: Steps

1. Connect and capture the data: Wait for --- END OF CAPTURE ---. 1. Analyze the capture. Use info command for metadata: Shows 3 channels: ch0 (reference), ch1 (data), ch2 (noise). 1. Focus on ch1. Look for patterns: Idle state is HIGH (1) Periodic falling edges = start bits Measure time between start bits to find character period 1. Calculate baud rate: Bit period ≈ 104.17 μs → 9600 baud Character frame = 10 bits (1 start + 8 data + 1 stop) = ~1041.67 μs 1. Decode UART 8N1: Start bit: falling e

```bash
nc  3800 > capture.csv
```

**Expected:** info

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `Hardware/Signal_Tap_Lain/solve/solve.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/Hardware/Signal_Tap_Lain/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
