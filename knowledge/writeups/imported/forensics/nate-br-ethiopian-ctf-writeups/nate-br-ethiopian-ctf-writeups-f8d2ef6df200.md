# The Foothold 03

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-06B98001B2558800`
> Repository: Nate-br/ethiopian-ctf-writeups
> Original path: BunaByte/EACAS/forensics/The Foothold 03.md
> Source: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Foothold%2003.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** EACAS
**Difficulty:** 

## Description

After the malicious file from Challenge 2 was executed, it didn't just run once the attacker wanted to make sure they could get back in even after a reboot. The malware created a Windows Scheduled Task that runs every time the system starts up, calling back to the attacker's server. This is how the attacker maintained persistent access to the network for days before deploying the ransomware. We've exported the Windows Security Event Logs from the compromised workstation. Find the name of the malicious scheduled task the attacker created. Files: the foothold.zip → artifacts/security_events.evtx (Windows Event Log, 69,632 bytes) Environment & prerequisites: OS: Linux Key tools: unzip, strings, python3, python-evtx

## Concept

After the malicious file from Challenge 2 was executed, it didn't just run once the attacker wanted to make sure they could get back in even after a reboot. The malware created a Windows Scheduled Task that runs every time the system starts up, calling back to the attacker's server. This is how the attacker maintained persistent access to the network for days before deploying the ransomware. We've exported the Windows Security Event Logs from the compromised workstation. Find the name of the malicious scheduled task the attacker created. Files: the foothold.zip → artifacts/security_events.evtx (Windows Event Log, 69,632 bytes) Environment & prerequisites: OS: Linux Key tools: unzip, strings, python3, python-evtx

## Objective

Reproduce the documented solution for The Foothold 03 and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 1. Extract the Challenge Archive
- 3. Extracting and Analyzing Event ID 4698
- 3. Extracting and Analyzing Event ID 4698 (command 2)

## Tools

python, strings, file

## Phases

### exfiltration: 1. Extract the Challenge Archive

The archive extracts a single Windows Event Log file: artifacts/security_events.evtx.

```bash
unzip -o "the foothold.zip"
Archive:  the foothold.zip
   creating: artifacts/
  inflating: artifacts/security_events.evtx
```

### exfiltration: 3. Extracting and Analyzing Event ID 4698

Windows logs Event ID 4698 whenever a scheduled task is created. Extracting this record using a Python script: Alternatively, searching the log for UTF-16LE strings confirms the task registration:

```python
import Evtx.Evtx as evtx
import xml.etree.ElementTree as ET

with evtx.Evtx("artifacts/security_events.evtx") as log:
    for record in log.records():
        xml_str = record.xml()
        root = ET.fromstring(xml_str)
        ns = {"ns": "http://schemas.microsoft.com/win/2004/08/events/event"}
        eid = root.find(".//ns:EventID", ns).text
        if eid == "4698":
            for data in root.findall(".//ns:Data", ns):
                name = data.attrib.get("Name")
                print(f"{name}: {data.text}")
```

### exfiltration: 3. Extracting and Analyzing Event ID 4698 (command 2)

Windows logs Event ID 4698 whenever a scheduled task is created. Extracting this record using a Python script: Alternatively, searching the log for UTF-16LE strings confirms the task registration:

```bash
strings -e l artifacts/security_events.evtx | grep -A 10 "TaskName"
TaskName
TaskContent
ClientProcessStartKey
ClientProcessId
ParentProcessId
RpcCallClientLocality
FQDN
\System_Telemetry_Updater

  
    Microsoft Windows System Telemetry Update Service.
```

## Lessons Learned

- Event ID 4698 is the primary Windows Security audit event for detecting scheduled task creation and persistence techniques (MITRE ATT&CK T1053.005).
- Adversaries frequently masquerade malicious tasks under plausible Windows maintenance names (such as "System Telemetry Updater") and set the flag to evade casual scrutiny.
- Even in brief event log snippets, correlating security audit modifications (Event 4719) with subsequent administrative actions (Event 4698) highlights deliberate staging by the threat actor.

## Source

- Repository: `Nate-br/ethiopian-ctf-writeups`
- Path: `BunaByte/EACAS/forensics/The Foothold 03.md`
- Commit: `d4d7fb1eb4726f6088db6b8db57db8802e6d1712`
- URL: https://github.com/Nate-br/ethiopian-ctf-writeups/blob/d4d7fb1eb4726f6088db6b8db57db8802e6d1712/BunaByte/EACAS/forensics/The%20Foothold%2003.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
