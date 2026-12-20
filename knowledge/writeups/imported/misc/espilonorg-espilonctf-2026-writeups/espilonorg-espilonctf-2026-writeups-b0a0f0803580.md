# Wired Airwave 013

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6DD00E4BA3ED8132`
> Repository: EspilonOrg/EspilonCTF-2026-Writeups
> Original path: IoT/Wired_Airwave_013/README.md
> Source: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Wired_Airwave_013/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** Unknown
**Difficulty:** medium

## Description

Clinique Sainte-Mika uses a wireless maintenance channel for Room 013 monitors. The RF backend exposes raw baseband IQ over TCP. Your objective: 1. Decode the FSK bursts from the IQ stream. 2. Recover the maintenance token hidden in service frames. 3. Submit the token on the control console. IQ Stream: tcp/:9001 Maintenance Console: tcp/:31337 Format: <REDACTED_FLAG>

## Concept

Clinique Sainte-Mika uses a wireless maintenance channel for Room 013 monitors. The RF backend exposes raw baseband IQ over TCP. Your objective: 1. Decode the FSK bursts from the IQ stream. 2. Recover the maintenance token hidden in service frames. 3. Submit the token on the control console. IQ Stream: tcp/:9001 Maintenance Console: tcp/:31337 Format: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for Wired Airwave 013 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Step 1 — Capture the IQ stream
- Step 1 — Capture the IQ stream (command 2)
- Step 5 — Collect maintenance frame parts
- Step 6 — Submit to the console

## Tools

netcat, python, git

## Phases

### analysis: Step 1 — Capture the IQ stream

The stream begins with a text banner: After the banner, raw binary IQ data follows. Save after the newline.

```bash
nc  9001 > capture.raw
# Wait a few seconds, then Ctrl+C
```

### analysis: Step 1 — Capture the IQ stream (command 2)

The stream begins with a text banner: After the banner, raw binary IQ data follows. Save after the newline.

Documented artifact:
IQ stream — int8 interleaved, samplerate=200000, encoding=2-FSK

### analysis: Step 5 — Collect maintenance frame parts

Valid decoded maintenance frames produce: Telemetry frames (type=0x01) are noise for this challenge. Token = <REDACTED_SECRET>

Documented artifact:
type=0x10 data=P1:0BS3RV3
type=0x10 data=P2:-L41N-868

### analysis: Step 6 — Submit to the console

The server returns the flag.

```bash
nc  31337
```

**Expected:** unlock 0BS3RV3-L41N-868

## Source

- Repository: `EspilonOrg/EspilonCTF-2026-Writeups`
- Path: `IoT/Wired_Airwave_013/README.md`
- Commit: `23430d6c1e622139d47cd4e4a7b1ec588f711588`
- URL: https://github.com/EspilonOrg/EspilonCTF-2026-Writeups/blob/23430d6c1e622139d47cd4e4a7b1ec588f711588/IoT/Wired_Airwave_013/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
