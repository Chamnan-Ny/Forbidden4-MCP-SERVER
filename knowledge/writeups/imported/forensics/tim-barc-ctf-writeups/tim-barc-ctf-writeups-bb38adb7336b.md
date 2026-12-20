# cyber defenders darkcrystal lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9003A0E86D193E32`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_darkcrystal_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_darkcrystal_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

DarkCrystal Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer, Volatility 3 Summary: This lab involved investigating a compromised machine through analysing Windows event logs and a memory dump. The primary tools used were EvtxECmd, Volatility 3, and timeline explorer. I found it relatively enjoyable, and learnt some new techniques, including parsing the entire event logs directory at once (I originally thought EvtxECmd could only parse one log file at a time). For those of you who enjoy memory forensics and analysing event logs, you should give this a go. Scenario: As a member of the DFIR team, you are assigned to investigate a security incident involving suspicious remote activity. Alerts have flagged unauthorized access attempts to internal systems and unusual outbound connections to unknown servers. Your mission is to

## Concept

DarkCrystal Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: EvtxECmd, Timeline Explorer, Volatility 3 Summary: This lab involved investigating a compromised machine through analysing Windows event logs and a memory dump. The primary tools used were EvtxECmd, Volatility 3, and timeline explorer. I found it relatively enjoyable, and learnt some new techniques, including parsing the entire event logs directory at once (I originally thought EvtxECmd could only parse one log file at a time). For those of you who enjoy memory forensics and analysing event logs, you should give this a go. Scenario: As a member of the DFIR team, you are assigned to investigate a security incident involving suspicious remote activity. Alerts have flagged unauthorized access attempts to internal systems and unusual outbound connections to unknown servers. Your mission is to

## Objective

Reproduce the documented solution for cyber defenders darkcrystal lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, strings, file, volatility

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** C:\Users\Administrator\Desktop\Start Here\Artifacts\Logs\ Microsoft-
Windows-Windows Defender_4Operational.evtx

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** .\EvtxECmd.exe -f ".\Microsoft-Windows-Windows Defender_4Operational.evtx"
--csv . --csvf defender_out.csv

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** .\EvtxECmd.exe -d "C:\Users\Administrator\Desktop\Start
Here\Artifacts\Logs" --csv . --csvf all_out.csv

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
python .\vol.py -f .\memory.dmp windows.pstree > pstree_out.csv
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
python .\vol.py -f .\memory.dmp windows.netscan
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
python .\vol.py -f .\memory.dmp windows.memmap --pid 10956 --dump
```

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_darkcrystal_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_darkcrystal_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
