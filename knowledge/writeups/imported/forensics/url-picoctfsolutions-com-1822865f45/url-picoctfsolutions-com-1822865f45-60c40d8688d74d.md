# Event-Viewing picoCTF 2025 Solution - picoctf 2025 event viewing

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7691FCFCEC7596AE`
> Repository: url/picoctfsolutions-com-1822865f45
> Original path: https://picoctfsolutions.com/picoctf-2025-event-viewing
> Source: https://picoctfsolutions.com/picoctf-2025-event-viewing
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** CTF Skills
**Difficulty:** 

## Description

A compromised Windows host keeps shutting down. You're given Security.evtx and must prove three events (install, registry change, shutdown) while extracting the Base64 flag pieces buried in the event data.

## Concept

A compromised Windows host keeps shutting down. You're given Security.evtx and must prove three events (install, registry change, shutdown) while extracting the Base64 flag pieces buried in the event data.

## Objective

Apply the documented picoctf 2025 event viewing technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently reproduced or executed in a challenge environment.

## Indicators

- A compromised Windows host keeps shutting down. You're given Security.evtx and must prove three events (install, registry change, shutdown) while extracting the Base64 flag pieces
- picoctf 2025 event viewing

## Tools

python, file

## Phases

### analysis: Recognize picoctf 2025 event viewing

A compromised Windows host keeps shutting down. You're given Security.evtx and must prove three events (install, registry change, shutdown) while extracting the Base64 flag pieces buried in the event data.

### exploitation: picoctf 2025 event viewing

Apply the documented picoctf 2025 event viewing technique with challenge-specific parameters and inspect the result.

**Expected:** file
 Security.evtx

### analysis: picoctf 2025 event viewing (implementation 2)

Apply the documented picoctf 2025 event viewing technique with challenge-specific parameters and inspect the result.

```bash
pip
 install
 python-evtx
  # or pip3 install python-evtx
```

### analysis: picoctf 2025 event viewing (implementation 3)

Apply the documented picoctf 2025 event viewing technique with challenge-specific parameters and inspect the result.

**Expected:** evtx_dump.py
 Security.evtx
 >
 output.xml

## Source

- Repository: `url/picoctfsolutions-com-1822865f45`
- Path: `https://picoctfsolutions.com/picoctf-2025-event-viewing`
- Commit: ``
- URL: https://picoctfsolutions.com/picoctf-2025-event-viewing

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
