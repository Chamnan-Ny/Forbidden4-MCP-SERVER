# cyber defenders weblogic lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F2516B67223060B2`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_weblogic_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_weblogic_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Unknown
**Difficulty:** 

## Description

WebLogic Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: MemProcFS, CyberChef, strings Summary: This lab involves investigating a Windows Server running WebLogic version

## Concept

WebLogic Lab Platform: CyberDefenders Category: Endpoint Forensics Difficulty: Medium Tools Used: MemProcFS, CyberChef, strings Summary: This lab involves investigating a Windows Server running WebLogic version

## Objective

Reproduce the documented solution for cyber defenders weblogic lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- {target_ip}.0. A Java process was identified as the parent of multiple PowerShell instances,
- {target_ip}.0. A Java process was identified as the parent of multiple PowerShell instances, (command 2)

## Tools

strings, file, volatility, cyberchef

## Phases

### exploitation: {target_ip}.0. A Java process was identified as the parent of multiple PowerShell instances,

confirming that it was the initial exploit vector. Further analysis of PowerShell command lines uncovered a reverse shell connection to the threat actor over port 1339. Subsequent analysis revealed evidence of Cobalt Strike being present on the host as svchost.exe. Exfiltrated data was uploaded to Pastebin. I found this lab a little boring, primarily due to how all the evidence was given to us (MemProcFS output), furthermore, Volatility and other tools were not present on the host. Scenario: The

```bash
strings pid.4344.dmp | grep -i "user-agent"
```

**Expected:** grep -i "weblogic" filescan.txt
...
HKLM\SYSTEM\CurrentControlSet\Services\PortProxy
...
grep -i "PortProxy" registry_keys.txt
...
grep "powershell.exe" cmdline.txt
...
grep -a "{target_ip}" pid.4344.dmp

### exploitation: {target_ip}.0. A Java process was identified as the parent of multiple PowerShell instances, (command 2)

confirming that it was the initial exploit vector. Further analysis of PowerShell command lines uncovered a reverse shell connection to the threat actor over port 1339. Subsequent analysis revealed evidence of Cobalt Strike being present on the host as svchost.exe. Exfiltrated data was uploaded to Pastebin. I found this lab a little boring, primarily due to how all the evidence was given to us (MemProcFS output), furthermore, Volatility and other tools were not present on the host. Scenario: The

```bash
strings pid.1488.vad.*
```

**Expected:** grep -i "weblogic" filescan.txt
...
HKLM\SYSTEM\CurrentControlSet\Services\PortProxy
...
grep -i "PortProxy" registry_keys.txt
...
grep "powershell.exe" cmdline.txt
...
grep -a "{target_ip}" pid.4344.dmp

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_weblogic_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_weblogic_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
