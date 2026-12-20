# Rick Roll Do Not Listen

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-6D3492A5444367FF`
> Repository: Dvd848/CTFs
> Original path: 2019_MITRE_CTF/Rick_Roll_Do_Not_Listen.md
> Source: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_MITRE_CTF/Rick_Roll_Do_Not_Listen.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: steganography

**Category:** `steganography`
**Subcategory:** `audio_steganography`
**Platform:** 2019 MITRE CTF
**Difficulty:** 

## Description

[Link to WAV file]* I don't know what you expected. A file was attached.

## Concept

[Link to WAV file]* I don't know what you expected. A file was attached.

## Objective

Reproduce the documented solution for Rick Roll Do Not Listen and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution:

## Tools

file, steghide

## Phases

### exploitation: Solution:

If we listen to the file, we hear the infamous Rick Astley song Never Gonna Give You Up. However, if we use steghide with an empty passphrase, we get the flag:

```bash
root@kali:/media/sf_CTFs/mitre/rick# steghide extract -sf RR.wav
Enter passphrase:
wrote extracted data to "flag.txt".
root@kali:/media/sf_CTFs/mitre/rick# cat flag.txt
<REDACTED_FLAG>
```

## Source

- Repository: `Dvd848/CTFs`
- Path: `2019_MITRE_CTF/Rick_Roll_Do_Not_Listen.md`
- Commit: `eaad41f2cb9679fd9be8ce6ab36018ec48008228`
- URL: https://github.com/Dvd848/CTFs/blob/eaad41f2cb9679fd9be8ce6ab36018ec48008228/2019_MITRE_CTF/Rick_Roll_Do_Not_Listen.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
