# cyber defenders szechuan suace lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-BB84B8C996268567`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_szechuan_suace_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_szechuan_suace_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

Szechuan Suace Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Volatility 3, Arsenal Image Mounter, Registry Explorer, EvtxECmd, Timeline Explorer, VirusTotal, Wireshark, NetworkMiner, DS Internals PowerShell framework, Crack Station, Event Log Explorer, FTK Imager Summary: This lab involved investing two compromised hosts, a Windows server (Domain Controller) and desktop. Analysis revealed that the initial access occurred on the domain controller via RDP from a Russian IP, which downloaded a malicious binary named coreupdater.exe to %SYSTEMROOT%\System32. The malware, identified as Metasploit, injected into spoolsv.exe. Persistence was achieved through Windows services and registry run keys. Further analysis uncovered lateral movement from the domain controller (Windows server) to the desktop via RDP. I really enjoyed this lab and found it quite

## Concept

Szechuan Suace Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Volatility 3, Arsenal Image Mounter, Registry Explorer, EvtxECmd, Timeline Explorer, VirusTotal, Wireshark, NetworkMiner, DS Internals PowerShell framework, Crack Station, Event Log Explorer, FTK Imager Summary: This lab involved investing two compromised hosts, a Windows server (Domain Controller) and desktop. Analysis revealed that the initial access occurred on the domain controller via RDP from a Russian IP, which downloaded a malicious binary named coreupdater.exe to %SYSTEMROOT%\System32. The malware, identified as Metasploit, injected into spoolsv.exe. Persistence was achieved through Windows services and registry run keys. Further analysis uncovered lateral movement from the domain controller (Windows server) to the desktop via RDP. I really enjoyed this lab and found it quite

## Objective

Reproduce the documented solution for cyber defenders szechuan suace lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, volatility, wireshark, radare2, impacket

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
python .\vol.py -f citadeldc01.mem windows.registry.hivelist –dump
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Microsoft\Windows NT\CurrentVersion

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** %SYSTEMROOT%\System32\config

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** CurrentControlSet\Services\Tcpip\Parameters\Interfaces

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** CurrentControlSet\Control\TimeZoneInformation

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

**Expected:** %SYSTEMROOT%\System32\winevt\Logs

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_szechuan_suace_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_szechuan_suace_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
