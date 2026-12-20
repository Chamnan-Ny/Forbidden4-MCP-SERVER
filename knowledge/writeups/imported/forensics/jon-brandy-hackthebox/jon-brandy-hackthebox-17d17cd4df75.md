# Export

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-8BF974335AD75E2F`
> Repository: jon-brandy/hackthebox
> Original path: Categories/Forensics/Export/README.md
> Source: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Forensics/Export/README.md
> License: GPL
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

We spotted a suspicious connection to one of our servers, and immediately took a memory dump. Can you figure out what the attackers were up to?

## Concept

We spotted a suspicious connection to one of our servers, and immediately took a memory dump. Can you figure out what the attackers were up to?

## Objective

Reproduce the documented solution for Export and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- STEPS:
- STEPS: (command 2)
- FLAG

## Tools

file, volatility, cyberchef

## Phases

### analysis: STEPS:

1. First, unzip the .zip file given. RESULT 2. Got a .raw file which is a memory dump of a system in which memory forensics was done to figure out what is going on during the time the dump created. 3. So let's use memory forensics tools named Volatility. RESULT 4. Based from the result, the top suggested profile is Win7SP1x64 which means that the system in question is likely a Windows 7 SP1 64 bit system. 5. Since the profile is determined, hence we can run this command: RESULT 6. The cmd.exe ca

```bash
vol.py -f WIN-LQS146OE2S1-20201027-142607.raw --profile=Win7SP1x64 pslistt
```

### analysis: STEPS: (command 2)

1. First, unzip the .zip file given. RESULT 2. Got a .raw file which is a memory dump of a system in which memory forensics was done to figure out what is going on during the time the dump created. 3. So let's use memory forensics tools named Volatility. RESULT 4. Based from the result, the top suggested profile is Win7SP1x64 which means that the system in question is likely a Windows 7 SP1 64 bit system. 5. Since the profile is determined, hence we can run this command: RESULT 6. The cmd.exe ca

```bash
vol.py -f WIN-LQS146OE2S1-20201027-142607.raw --profile=Win7SP1x64 cmdscan
```

### flag_recovery: FLAG

Perform the documented FLAG step.

Documented artifact:
<REDACTED_FLAG>

## Source

- Repository: `jon-brandy/hackthebox`
- Path: `Categories/Forensics/Export/README.md`
- Commit: `cb653705b9b2151d2446632c9c22f19e97d2ae29`
- URL: https://github.com/jon-brandy/hackthebox/blob/cb653705b9b2151d2446632c9c22f19e97d2ae29/Categories/Forensics/Export/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
