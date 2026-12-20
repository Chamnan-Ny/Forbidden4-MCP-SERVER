---
id: challenge-downgrade-92ba4a
name: Downgrade
description: During recent auditing, we noticed that network authentication is not forced upon remote connections to our Windows 2012 server. That led us to investigate our system for suspicious logins further. Provided the server's event logs, can you find any suspicious successful login? Difficulty: Medium Overall difficulty for me: Medium In this challenge, you can spawn a docker instance and download a file: Bunch of Windows Event Logs!
category: forensics
triggers: [downgrade, log_analysis, unknown]
tools: [netcat, python, file, docker]
artifacts: [.zip]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: siunam321-ctf-writeups-3567f05f7759
source_type: challenge
version: 1.0.0
level: technique
depends_on: [forensics-category-overview]
references: [skill:forensics-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Downgrade

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `siunam321-ctf-writeups-3567f05f7759.json` (`TECH-9A070040C564F11A`)
**Source validation:** `imported`

## When to use

- Downgrade
- log_analysis
- Unknown

## Steps

### 1. Background

During recent auditing, we noticed that network authentication is not forced upon remote connections to our Windows 2012 server. That led us to investigate our system for suspicious logins further. Provided the server's event logs, can you find any suspicious successful login? Difficulty: Medium Overall difficulty for me: Medium In this challenge, you can spawn a docker instance and download a file: Bunch of Windows Event Logs!

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Downgrade] └─# unzip forensics_downgrade.zip Archive: forensics_downgrade.zip inflating: Logs/Application.evtx inflating: Logs/HardwareEvents.evtx inflating: Logs/Internet Explorer.evtx inflating: Logs/Key Management Service.evtx inflating: Logs/Microsoft-Windows-ApplicationResourceManagementSystem%4Operational.evtx inflating: Logs/Microsoft-Windows-AppModel-Runtime%4Admin.evtx inflating: Logs/Microsoft-Windows-AppReadiness%4Admin.evtx inflating: Logs

### 2. Question 1

To inspect those logs, I'll fire up my Windows 10 Pro virtual machine, and transfer those logs: In the Event Viewer, we can see that Security contains information about logon and logoff events: Answer: Security Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Downgrade] └─# nc {target_ip} 31944 +-----------+---------------------------------------------------------+ | Title | Description | +-----------+---------------------------------------------------------+ | Downgrade | During recent auditing, we noticed that | | | network authentication is not forced upon remote | | | connections to our Windows 2012 server. That | | | led us to investigate our system for | | | suspicious logins further. Provided the server's event | | | logs, can you find any suspicious successful | | | login? | +-----------+---------------------------------------------------------+ Which event log contains information about logon and logoff events? (for example: Setup) >

**Expected:** Which event log contains information about logon and logoff events? (for example: Setup) > Security [+] Correct!

### 3. Question 1 (command 2)

To inspect those logs, I'll fire up my Windows 10 Pro virtual machine, and transfer those logs: In the Event Viewer, we can see that Security contains information about logon and logoff events: Answer: Security Documented artifact: ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Downgrade] └─# python3 -m http.server 80 Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ... PS C:\Users\Student\Desktop> Invoke-WebRequest -Uri http://{target_ip}/forensics_downgrade.zip -OutFile forensics_downgrade.zip

**Expected:** Which event log contains information about logon and logoff events? (for example: Setup) > Security [+] Correct!

### 4. Question 3

Answer: Kerberos Documented artifact: Which is the default Active Directory authentication protocol? (for example: http) >

**Expected:** Which is the default Active Directory authentication protocol? (for example: http) > Kerberos [+] Correct!

### 5. Question 4

Answer: NTLM Documented artifact: Looking at all the logon events, what is the AuthPackage that stands out as different from all the rest? (for example: http) >

**Expected:** Looking at all the logon events, what is the AuthPackage that stands out as different from all the rest? (for example: http) > NTLM [+] Correct!

### 6. Question 5

After going through all the NTLM AuthPackage, I found 1 login log very sussy: WorkstationName: kali Hmm... This looks like is the attacker, let's grep the UTC timestamp: Answer: 2022-09-28T13:10:57 We got the flag! Documented artifact: What is the timestamp of the suspicious login (yyyy-MM-ddTHH:mm:ss) UTC? (for example, 2021-10-10T08:23:12) >

**Expected:** What is the timestamp of the suspicious login (yyyy-MM-ddTHH:mm:ss) UTC? (for example, 2021-10-10T08:23:12) > 2022-09-28T13:10:57 [+] Correct! [+] Here is the flag: <REDACTED_FLAG>

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
