# Welcome Call!

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FDB5D3BA29166C59`
> Repository: kristoferUA/sunshine-CTF-2026-writeups
> Original path: welcome-call-writeup/README.md
> Source: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/welcome-call-writeup/README.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `network_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

The SIP exchange sets up a one-way stream from {target_ip}:4000 to {target_ip}:4002 using PCMU at 8 kHz. The recording says, “Thank you for playing.”

## Concept

The SIP exchange sets up a one-way stream from {target_ip}:4000 to {target_ip}:4002 using PCMU at 8 kHz. The recording says, “Thank you for playing.”

## Objective

Reproduce the documented solution for Welcome Call! and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Building the flag
- Result

## Tools

wireshark

## Phases

### flag_recovery: Building the flag

The message gives the flag text directly. Write the spoken words in lowercase, remove the spaces, and use the SunshineCTF sun{...} format:

**Expected:** Thank you for playing
        ↓ lowercase and remove spaces
thankyouforplaying
        ↓ add the event format
<REDACTED_FLAG>

### analysis: Result

The recovered flag is:

**Expected:** <REDACTED_FLAG>

## Source

- Repository: `kristoferUA/sunshine-CTF-2026-writeups`
- Path: `welcome-call-writeup/README.md`
- Commit: `2e12fc9ed79dfea1ebff0d55f06614e1522bba8f`
- URL: https://github.com/kristoferUA/sunshine-CTF-2026-writeups/blob/2e12fc9ed79dfea1ebff0d55f06614e1522bba8f/welcome-call-writeup/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
