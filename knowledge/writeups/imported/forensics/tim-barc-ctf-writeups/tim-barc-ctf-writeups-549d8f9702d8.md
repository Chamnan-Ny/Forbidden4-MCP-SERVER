# cyber defenders akira lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-611489AE8C2F41D0`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_akira_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_akira_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

Akira Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Volatility 3, MemProcFS, EvtxECmd, Timeline Explorer, Strings, Notepad++ Summary: This lab involved investigating a memory image taken from a Windows machine that was infected with Akira ransomware. The primary tools used were Volatility 3, MemProcFS, EvtxECmd, and Timeline Explorer. I found this lab really enjoyable, and highly recommend it for those who enjoy memory forensics. Scenario: As a member of the DFIR team, you're tasked with investigating a ransomware attack involving Akira ransomware that has impacted critical systems. You’ve been provided with a memory dump from one of the compromised machines. Your goal is to analyze the memory for indicators of compromise, trace the ransomware’s entry point, and identify any malicious activity to assess the incident and guide the response strate

## Concept

Akira Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: Volatility 3, MemProcFS, EvtxECmd, Timeline Explorer, Strings, Notepad++ Summary: This lab involved investigating a memory image taken from a Windows machine that was infected with Akira ransomware. The primary tools used were Volatility 3, MemProcFS, EvtxECmd, and Timeline Explorer. I found this lab really enjoyable, and highly recommend it for those who enjoy memory forensics. Scenario: As a member of the DFIR team, you're tasked with investigating a ransomware attack involving Akira ransomware that has impacted critical systems. You’ve been provided with a memory dump from one of the compromised machines. Your goal is to analyze the memory for indicators of compromise, trace the ransomware’s entry point, and identify any malicious activity to assess the incident and guide the response strate

## Objective

Reproduce the documented solution for cyber defenders akira lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 3. This plugin can identify processes, even hidden ones, that were present at the time of the
- 3. This plugin can identify processes, even hidden ones, that were present at the time of the (command 2)

## Tools

python, strings, file, volatility

## Phases

### analysis: 3. This plugin can identify processes, even hidden ones, that were present at the time of the

memory capture. • Immediately I notice PSEXESVC.exe. PSEXESVC.exe is a core component of the PsExec tool, used for remotely executing processes on computers. Whilst this tool has legitimate uses, it is often leveraged by threat actors to remotely execute programs. Answer: PSEXESVC.exe Identifying the attacker's initial commands reveals their intentions and the level of access they gained. What was the first command executed remotely to begin system enumeration? Navigating back to the parsed Sysm

```bash
python .\vol.py -f "C:\Users\Administrator\Desktop\Start
Here\Artifacts\memory.dmp" windows.psscan
```

**Expected:** reveals their intentions and the level of access they gained.

### analysis: 3. This plugin can identify processes, even hidden ones, that were present at the time of the (command 2)

memory capture. • Immediately I notice PSEXESVC.exe. PSEXESVC.exe is a core component of the PsExec tool, used for remotely executing processes on computers. Whilst this tool has legitimate uses, it is often leveraged by threat actors to remotely execute programs. Answer: PSEXESVC.exe Identifying the attacker's initial commands reveals their intentions and the level of access they gained. What was the first command executed remotely to begin system enumeration? Navigating back to the parsed Sysm

```bash
strings.exe .\memory.dmp > strings.txt
```

**Expected:** reveals their intentions and the level of access they gained.

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_akira_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_akira_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
