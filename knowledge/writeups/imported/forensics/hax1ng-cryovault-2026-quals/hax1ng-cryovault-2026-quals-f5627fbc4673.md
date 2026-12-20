# SDR capture notes

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-65C03FC275F540DB`
> Repository: hax1ng/Cryovault-2026-Quals
> Original path: forensics/phantom-mesh/docs/sdr-capture.md
> Source: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/phantom-mesh/docs/sdr-capture.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `general`
**Platform:** Cryovault 2026 Quals
**Difficulty:** 

## Description

DUT: LM-COORD-24A, mains powered, running factory firmware 1.3.4. RF tap: Directional coupler on the antenna port, -20 dB tap into a USRP B210 at 2440 MHz (channel 15), 4 Ms/s, complex float32 (I+Q). Trigger: DUT exposes a header pin JX2.6 that goes high just before the MAC layer calls tx_start() for an outbound frame. We routed that into the USRP PPS input so every record starts at the same point in the TX pipeline. Each record is 2500 samples long (~625 µs). Scope: Only the 2500 records captured while a KEY_CONFIRM was being transmitted are included here. We correlated against the TX FIFO snoop (JX2.7) to filter out other frame types.

## Concept

Reproduce the documented solution for SDR capture notes and recover the flag.

## Objective

Reproduce the documented solution for SDR capture notes and recover the flag.

## Prerequisites

- DUT: LM-COORD-24A, mains powered, running factory firmware 1.3.4. RF tap: Directional coupler on the antenna port, -20 dB tap into a USRP B210 at 2440 MHz (channel 15), 4 Ms/s, complex float32 (I+Q). Trigger: DUT exposes a header pin JX2.6 that goes high just before the MAC layer calls tx_start() for an outbound frame. We routed that into the USRP PPS input so every record starts at the same point

## Validation Notes

Extracted from a public write-up; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- File format
- File format (command 2)

## Tools

python, file

## Phases

### analysis: File format

traces/iq.npz is a NumPy archive: traces/nonces.csv has two columns: The nonce in each row is the exact 16-byte value that went on the air in the KEY_CONFIRM frame transmitted while that I/Q record was being captured.

```python
import numpy as np
iq = np.load("traces/iq.npz")["iq"]   # shape (2500, 2500), complex64
```

### analysis: File format (command 2)

traces/iq.npz is a NumPy archive: traces/nonces.csv has two columns: The nonce in each row is the exact 16-byte value that went on the air in the KEY_CONFIRM frame transmitted while that I/Q record was being captured.

Documented artifact:
trace_index, nonce_hex
0, c99f...6a
1, 02d3...11
...

## Source

- Repository: `hax1ng/Cryovault-2026-Quals`
- Path: `forensics/phantom-mesh/docs/sdr-capture.md`
- Commit: `f93878a9e631c8fa68c5a49d1e1add381aec4b5b`
- URL: https://github.com/hax1ng/Cryovault-2026-Quals/blob/f93878a9e631c8fa68c5a49d1e1add381aec4b5b/forensics/phantom-mesh/docs/sdr-capture.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
