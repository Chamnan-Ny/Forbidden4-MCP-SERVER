# C2 Traffic and Protocol Analysis - DarkComet RAT Forensics (CrewCTF 2023)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BD5283103B4CE31C`
> Repository: ljagiello/ctf-skills
> Original path: ctf-malware/c2-and-protocols.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#darkcomet-rat-forensics-crewctf-2023
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Identify and analyze DarkComet RAT artifacts in memory dumps and disk images.

## Concept

Apply the documented DarkComet RAT Forensics (CrewCTF 2023) technique when a challenge shows the same pattern.

## Objective

Apply the documented DarkComet RAT Forensics (CrewCTF 2023) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Identify and analyze DarkComet RAT artifacts in memory dumps and disk images.
- DarkComet RAT Forensics (CrewCTF 2023)

## Tools

volatility

## Phases

### analysis: Recognize DarkComet RAT Forensics (CrewCTF 2023)

Identify and analyze DarkComet RAT artifacts in memory dumps and disk images.

### exploitation: DarkComet RAT Forensics (CrewCTF 2023)

Apply the documented darkcomet rat forensics (crewctf 2023) technique with challenge-specific parameters and inspect the result.

```bash
# DarkComet keylogger log locations:
# %APPDATA%/dclogs/YYYY-MM-DD-N.dc
# Format: plaintext with window titles and keystrokes

# Volatility: find DarkComet artifacts
vol -f memory.dmp windows.filescan | grep -i dclogs
vol -f memory.dmp windows.filescan | grep -i "\.dc$"

# Dump the keylogger files
vol -f memory.dmp windows.dumpfiles --dump-dir=output -Q 

# DarkComet persistence:
# Registry: HKCU\Software\Microsoft\Windows\CurrentVersion\Run
# Points to: rundll32.exe wrapper or direct executable
# Check with:
vol -f memory.dmp windows.registry.printkey --key "Software\Microsoft\Windows\CurrentVersion\Run"

# DarkComet network indicators:
# Default port: 1604
# Mutex: typically "DarkComet" or custom string
# Process: often injects into legitimate process (svchost.exe, explorer.exe)
vol -f memory.dmp windows.netscan | grep 1604
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-malware/c2-and-protocols.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-malware/c2-and-protocols.md#darkcomet-rat-forensics-crewctf-2023

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
