# CTF Forensics - Disk and Memory Analysis - Memory Forensics (Volatility 3)

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-43F6496E891AA8C4`
> Repository: ljagiello/ctf-skills
> Original path: ctf-forensics/disk-and-memory.md
> Source: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#memory-forensics-volatility-3
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** CTF Skills
**Difficulty:** 

## Description

Common plugins: windows.pslist / windows.pstree - Process listing windows.cmdline - Command line arguments windows.netscan - Network connections windows.filescan - File objects in memory windows.dumpfiles - Extract files by physical address windows.mftscan - MFT FILE objects in memory (timestamps, filenames). Note: mftparser was Volatility 2 only; Vol3 uses mftscan

## Concept

Apply the documented Memory Forensics (Volatility 3) technique when a challenge shows the same pattern.

## Objective

Apply the documented Memory Forensics (Volatility 3) technique when a challenge shows the same pattern.

## Validation Notes

Extracted from a public technique handbook; not independently executed. Static parse check: 1/1 snippets parsed; none executed.

## Indicators

- Common plugins: windows.pslist / windows.pstree - Process listing windows.cmdline - Command line arguments windows.netscan - Network connections windows.filescan - File objects in
- Memory Forensics (Volatility 3)

## Tools

file, volatility

## Phases

### analysis: Recognize Memory Forensics (Volatility 3)

Common plugins: windows.pslist / windows.pstree - Process listing windows.cmdline - Command line arguments windows.netscan - Network connections windows.filescan - File objects in memory windows.dumpfiles - Extract files by physical address windows.mftscan - MFT FILE objects in memory (timestamps, filenames). Note: mftparser was Volatility 2 only; Vol3 uses mftscan

### exploitation: Memory Forensics (Volatility 3)

Apply the documented memory forensics (volatility 3) technique with challenge-specific parameters and inspect the result.

```bash
vol -f memory.dmp windows.info
vol -f memory.dmp windows.pslist
vol -f memory.dmp windows.cmdline
vol -f memory.dmp windows.netscan
vol -f memory.dmp windows.filescan
vol -f memory.dmp windows.dumpfiles --physaddr 
vol -f memory.dmp windows.mftscan | grep flag
```

## Source

- Repository: `ljagiello/ctf-skills`
- Path: `ctf-forensics/disk-and-memory.md`
- Commit: `20d182d9377f0467830f314bb0f843cae4dbf55e`
- URL: https://github.com/ljagiello/ctf-skills/blob/20d182d9377f0467830f314bb0f843cae4dbf55e/ctf-forensics/disk-and-memory.md#memory-forensics-volatility-3

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
