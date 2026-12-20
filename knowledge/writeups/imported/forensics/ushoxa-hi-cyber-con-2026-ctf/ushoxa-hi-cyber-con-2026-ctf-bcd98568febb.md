# Memory Liar

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-85F453E7A9F398F5`
> Repository: ushoxa/HI-Cyber-Con-2026-CTF
> Original path: Forensics/Memory Liar/Memory Liar.md
> Source: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Memory%20Liar/Memory%20Liar.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `file_recovery`
**Platform:** HI Cyber Con 2026 CTF
**Difficulty:** 

## Description

strings finds this straight away: It's bait for anyone who only greps. The audit "says it's clean", which is exactly what the title warns about.

## Concept

strings finds this straight away: It's bait for anyone who only greps. The audit "says it's clean", which is exactly what the title warns about.

## Objective

Reproduce the documented solution for Memory Liar and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. The decoy
- 3. The payload

## Tools

strings, file

## Phases

### analysis: 1. The decoy

strings finds this straight away: It's bait for anyone who only greps. The audit "says it's clean", which is exactly what the title warns about.

Documented artifact:
Status: System integrity validated. No hidden tasks or hooks found.
Forensics Verification Token: <REDACTED_SECRET>

### analysis: 3. The payload

Right after the hidden process, at 0x35f000, there's a tagged blob: It sits next to the C2 address c2.darkshadow-apt.org:8443 and the marker OP_SHADOW_LIAR_ACTIVE. XOR the 51 data bytes with 0x5d to get the flag.

Documented artifact:
52 4f 4f 54 | 39 05 00 00 | 5d 00 00 00 | 33 00 00 00 | 35 34 1e 09 ...
  "ROOT"       pid=1337      key=0x5d      len=51        data

## Source

- Repository: `ushoxa/HI-Cyber-Con-2026-CTF`
- Path: `Forensics/Memory Liar/Memory Liar.md`
- Commit: `5a244e972dd80965ae1d786de3661c334351a04e`
- URL: https://github.com/ushoxa/HI-Cyber-Con-2026-CTF/blob/5a244e972dd80965ae1d786de3661c334351a04e/Forensics/Memory%20Liar/Memory%20Liar.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
