# Downgrade

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9A070040C564F11A`
> Repository: siunam321/CTF-Writeups
> Original path: HackTheBoo/Forensics/Downgrade/README.md
> Source: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Forensics/Downgrade/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

During recent auditing, we noticed that network authentication is not forced upon remote connections to our Windows 2012 server. That led us to investigate our system for suspicious logins further. Provided the server's event logs, can you find any suspicious successful login? Difficulty: Medium Overall difficulty for me: Medium In this challenge, you can spawn a docker instance and download a file: Bunch of Windows Event Logs!

## Concept

During recent auditing, we noticed that network authentication is not forced upon remote connections to our Windows 2012 server. That led us to investigate our system for suspicious logins further. Provided the server's event logs, can you find any suspicious successful login? Difficulty: Medium Overall difficulty for me: Medium In this challenge, you can spawn a docker instance and download a file: Bunch of Windows Event Logs!

## Objective

Reproduce the documented solution for Downgrade and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Background
- Question 1
- Question 1 (command 2)
- Question 3

## Tools

netcat, python, file, docker

## Phases

### analysis: Background

During recent auditing, we noticed that network authentication is not forced upon remote connections to our Windows 2012 server. That led us to investigate our system for suspicious logins further. Provided the server's event logs, can you find any suspicious successful login? Difficulty: Medium Overall difficulty for me: Medium In this challenge, you can spawn a docker instance and download a file: Bunch of Windows Event Logs!

**Expected:** ┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Downgrade]
└─# unzip forensics_downgrade.zip 
Archive:  forensics_downgrade.zip
  inflating: Logs/Application.evtx   
  inflating: Logs/HardwareEvents.evtx  
  inflating: Logs/Internet Explorer.evtx  
  inflating: Logs/Key Management Service.evtx  
  inflating: Logs/Microsoft-Windows-ApplicationResourceManagementSystem%4Operational.evtx  
  inflating: Logs/Microsoft-Windows-AppModel-Runtime%4Admin.evtx  
  inflating: Logs/Microsoft-Windows-AppReadiness%4Admin.evtx  
  inflating: Logs/Microsoft-Windows-AppReadiness%4Operational.evtx  
  inflating: Logs/Microsoft-Windows-AppXDeployment%4Operational.evtx  
[...]

### analysis: Question 1

To inspect those logs, I'll fire up my Windows 10 Pro virtual machine, and transfer those logs: In the Event Viewer, we can see that Security contains information about logon and logoff events: Answer: Security

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Downgrade]
└─# nc {target_ip} 31944 

+-----------+---------------------------------------------------------+
|   Title   |                       Description                       |
+-----------+---------------------------------------------------------+
| Downgrade |         During recent auditing, we noticed that         |
|           |     network authentication is not forced upon remote    |
|           |       connections to our Windows 2012 server. That      |
|           |           led us to investigate our system for          |
|           |  suspicious logins further. Provided the server's event |
|           |       logs, can you find any suspicious successful      |
|           |                          login?                         |
+-----------+---------------------------------------------------------+

Which event log contains information about logon and logoff events? (for example: Setup)
>

**Expected:** Which event log contains information about logon and logoff events? (for example: Setup)

> Security     
[+] Correct!

### analysis: Question 1 (command 2)

To inspect those logs, I'll fire up my Windows 10 Pro virtual machine, and transfer those logs: In the Event Viewer, we can see that Security contains information about logon and logoff events: Answer: Security

Documented artifact:
┌──(root🌸siunam)-[~/ctf/HackTheBoo/Forensics/Downgrade]
└─# python3 -m http.server 80    
Serving HTTP on 0.0.0.0 port 80 (http://0.0.0.0:80/) ...

PS C:\Users\Student\Desktop> Invoke-WebRequest -Uri http://{target_ip}/forensics_downgrade.zip -OutFile forensics_downgrade.zip

**Expected:** Which event log contains information about logon and logoff events? (for example: Setup)

> Security     
[+] Correct!

### analysis: Question 3

Answer: Kerberos

Documented artifact:
Which is the default Active Directory authentication protocol? (for example: http)
>

**Expected:** Which is the default Active Directory authentication protocol? (for example: http)
> Kerberos
[+] Correct!

### analysis: Question 4

Answer: NTLM

Documented artifact:
Looking at all the logon events, what is the AuthPackage that stands out as different from all the rest? (for example: http)
>

**Expected:** Looking at all the logon events, what is the AuthPackage that stands out as different from all the rest? (for example: http)

> NTLM
[+] Correct!

### analysis: Question 5

After going through all the NTLM AuthPackage, I found 1 login log very sussy: WorkstationName: kali Hmm... This looks like is the attacker, let's grep the UTC timestamp: Answer: 2022-09-28T13:10:57 We got the flag!

Documented artifact:
What is the timestamp of the suspicious login (yyyy-MM-ddTHH:mm:ss) UTC? (for example, 2021-10-10T08:23:12)
>

**Expected:** What is the timestamp of the suspicious login (yyyy-MM-ddTHH:mm:ss) UTC? (for example, 2021-10-10T08:23:12)
> 2022-09-28T13:10:57
[+] Correct!

[+] Here is the flag: <REDACTED_FLAG>

## Source

- Repository: `siunam321/CTF-Writeups`
- Path: `HackTheBoo/Forensics/Downgrade/README.md`
- Commit: `da3d58ac75cd60100efc9c824c55750688cd238e`
- URL: https://github.com/siunam321/CTF-Writeups/blob/da3d58ac75cd60100efc9c824c55750688cd238e/HackTheBoo/Forensics/Downgrade/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
