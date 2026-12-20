# cyber defenders hafinumapt lab

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-2D9DE4FDEA163901`
> Repository: tim-barc/ctf_writeups
> Original path: writeups/cyber_defenders_hafinumapt_lab.pdf
> Source: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_hafinumapt_lab.pdf
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `memory_forensics`
**Platform:** Unknown
**Difficulty:** 

## Description

HafinumAPT Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Hard Tools Used:

## Concept

HafinumAPT Lab Platform: CyberDefenders Category: Threat Hunting Difficulty: Hard Tools Used:

## Objective

Reproduce the documented solution for cyber defenders hafinumapt lab and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- ELK
- {target_ip}. Using the following query, we can hunt for successful authentication attempts

## Tools

file

## Phases

### analysis: ELK

Summary: This lab involves responding to an attack targeting a manufacturing plan that used industrial control systems (ICS). The threat actor infiltrated the network via a brute-force attack on the Administrator account from the host FancyPoodly ({target_ip}). After gaining access, the threat actor used certutil to download Procdump.zip, disabled Windows Defender, and dumped LSASS memory. They also installed a legitimate version of TeamViewer to maintain persistence on the machine. The threat a

**Expected:** winlog.provider_name : "Microsoft-Windows-Windows Defender" and
event.code : 1116
...
winlog.provider_name : "Microsoft-Windows-Windows Defender" and
event.code : 1117
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code : 1
AND winlog.event_data.CommandLine : *procdump.zip*
...
winlog.provider_name : "Microsoft-Windows-Windows Defender" and
event.code : 5001
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND
winlog.event_id: 1 AND @timestamp >= "2021-03-12T00:00:00.000Z" and
@timestamp <= "2021-03-12T23:59:59.999Z"
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code : 1
AND winlog.event_data.Image : *procdump*
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code : 1
AND winlog.event_data.CommandLine : *lsass*
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code : 1
AND winlog.event_data.Image : *procdump*
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code :
11 AND winlog.event_data.Image : *procdump*
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code : 1
AND winlog.event_data.Image : *TeamViewer*
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code :
22 AND w

### analysis: {target_ip}. Using the following query, we can hunt for successful authentication attempts

(Event ID 4624) that occurred after this time from the threat actor’s IP: • On Mar 11, 2021, at 20:26:52, we can see a successful authentication from {target_ip} as Administrator: Answer: 2021-03-11 20:26 When the attacker successfully logged into the host using RDP for the first time? When a user authenticates using RDP, it records logon type 10 in Event ID 4624 logs. The following query hunts for this logon type: • This generates one result: To find when the threat actor logged into the host u

**Expected:** winlog.channel: "Security" and winlog.event_id: "4624" AND
winlog.event_data.IpAddress : "{target_ip}"
...
winlog.channel: "Security" and winlog.event_id: "4624" AND
winlog.event_data.LogonType : "10" AND winlog.event_data.IpAddress :
{target_ip}
...
winlog.channel : "Microsoft-Windows-TerminalServices-
LocalSessionManager/Operational" AND event.code : 21
...
winlog.channel : "Microsoft-Windows-TerminalServices-
LocalSessionManager/Operational" AND event.code : 23 AND
winlog.user_data.SessionID : 2
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code : 1
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code :
11 AND @timestamp >= "2021-03-12T00:00:00+11:00" AND @timestamp <
"2021-03-13T00:00:00+11:00"
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code :
11 AND winlog.event_data.TargetFilename : *backwash.bat*
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code :
15 AND winlog.event_data.TargetFilename : *backwash.bat*
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code :
11 AND winlog.event_data.TargetFilename : *backwash.bat*
...
winlog.provider_name : "Microsoft-Windows-Sysmon" AND event.code :
15

## Source

- Repository: `tim-barc/ctf_writeups`
- Path: `writeups/cyber_defenders_hafinumapt_lab.pdf`
- Commit: `0dde10d9fa516621040828b60a2a91584ba07515`
- URL: https://github.com/tim-barc/ctf_writeups/blob/0dde10d9fa516621040828b60a2a91584ba07515/writeups/cyber_defenders_hafinumapt_lab.pdf

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
