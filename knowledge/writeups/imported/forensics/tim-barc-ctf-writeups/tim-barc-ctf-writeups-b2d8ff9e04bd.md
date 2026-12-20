# cyber defenders zerologon lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-EDFF7084FF5995E6`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_zerologon_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_zerologon_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Zerologon Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: MFTECmd, Timeline Explorer, LECmd, EvtxECmd, CyberChef, Notepad++, Event Log Explorer Summary: This lab involves investigating a small-scale intrusion that began with a phishing email. The threat actor delivered a malicious ZIP file (documents.zip) containing a batch script (eyewear.bat) and an executable (easygoing.exe). Once executed, the malware established C2 communications with {target_ip}, conducted reconnaissance, and attempted privilege escalation via named pipe impersonation. Evidence in Sysmon logs revealed LSASS access for credential dumping and use of compromised credentials for lateral movement using WMIC. Persistence was achieved by creating a scheduled task running a malicious PowerShell script, while another script staged user data from C:\Users\ for exfiltration. Lateral mo

## Concept

Zerologon Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Hard Tools Used: MFTECmd, Timeline Explorer, LECmd, EvtxECmd, CyberChef, Notepad++, Event Log Explorer Summary: This lab involves investigating a small-scale intrusion that began with a phishing email. The threat actor delivered a malicious ZIP file (documents.zip) containing a batch script (eyewear.bat) and an executable (easygoing.exe). Once executed, the malware established C2 communications with {target_ip}, conducted reconnaissance, and attempted privilege escalation via named pipe impersonation. Evidence in Sysmon logs revealed LSASS access for credential dumping and use of compromised credentials for lateral movement using WMIC. Persistence was achieved by creating a scheduled task running a malicious PowerShell script, while another script staged user data from C:\Users\ for exfiltration. Lateral mo

## Objective

Reproduce the documented solution for cyber defenders zerologon lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- TLDR:

## Tools

file, cyberchef

## Phases

### analysis: TLDR:

Use MFTECmd to parse the MFT file. Filter for the .zip file extension and focus on a suspicious zip file within the Downloads folder. If you filter for the parent path of this zip file, you can find the generated shortcut file. In this lab, we are provided with triage images for 4 machines: To find the ZIP archive sent in the phishing email, I am going to parse and analyse the MFT for each machine, starting with FIN-PC. The Master File Table ($MFT) is a database that tracks all object (file and

**Expected:** .\MFTECmd.exe -f "C:\Users\Administrator\Desktop\Start
Here\Artifacts\FIN-PC\`$MFT" --csv . --csvf FIN-PC-MFT-OUT.csv
...
o
...
o
...
o
...
.\LECmd.exe -d "C:\Users\Administrator\Desktop\Start
Here\Artifacts\FIN-
PC\Users\esmith\AppData\Roaming\Microsoft\Windows\Recent" --csv . --
csvf esmith-lnk-out.csv
...
o
...
o
...
o

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_zerologon_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_zerologon_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
