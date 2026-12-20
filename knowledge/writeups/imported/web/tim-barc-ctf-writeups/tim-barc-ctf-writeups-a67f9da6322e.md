# cyber defenders icedid 2 lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-FA827070096C01F9`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_icedid_2_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_icedid_2_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

IcedID 2 Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Volatility 3, Notepad++, MemProcFS, VirusTotal Summary: This challenge involved investigating a memory dump from a Windows machine infected with IcedID. The primary tools used were Volatility 3, MemProcFS, text editor, and VirusTotal. I found this room relatively enjoyable, although due to the size of the memory dump, it did take a while to process which was a tad annoying. Scenario: You are a forensic analyst investigating a critical ransomware attack at a major financial institution. Your job is to analyze the memory image from the affected endpoint. Trace the attack from its origin, identify lateral movements, uncover persistence methods, and analyze any control commands. You are a forensic analyst responding to a ransomware incident at a prominent financial institution. A workstation was

## Concept

IcedID 2 Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Volatility 3, Notepad++, MemProcFS, VirusTotal Summary: This challenge involved investigating a memory dump from a Windows machine infected with IcedID. The primary tools used were Volatility 3, MemProcFS, text editor, and VirusTotal. I found this room relatively enjoyable, although due to the size of the memory dump, it did take a while to process which was a tad annoying. Scenario: You are a forensic analyst investigating a critical ransomware attack at a major financial institution. Your job is to analyze the memory image from the affected endpoint. Trace the attack from its origin, identify lateral movements, uncover persistence methods, and analyze any control commands. You are a forensic analyst responding to a ransomware incident at a prominent financial institution. A workstation was

## Objective

Reproduce the documented solution for cyber defenders icedid 2 lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, volatility

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python .\vol.py -f .\memory.dmp filescan > filescan_out.txt
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
python .\vol.py -f .\memory.dmp filescan | Select-String -Pattern "\.iso$"

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** .\memprocfs.exe -f "C:\Users\Administrator\Desktop\Start
Here\Artifacts\memory.dmp" -forensic 1

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
python .\vol.py -f .\memory.dmp windows.cmdline > cmdline_out.txt
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
python .\vol.py -f .\memory.dmp dlllist --pid 3312
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Get-FileHash -Algorithm SHA256 .\pefile.dll

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_icedid_2_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_icedid_2_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
