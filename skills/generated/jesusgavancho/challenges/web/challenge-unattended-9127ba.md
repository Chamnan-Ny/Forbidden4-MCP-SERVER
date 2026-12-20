---
id: challenge-unattended-9127ba
name: Unattended
description: Use your Windows forensics knowledge to investigate an incident.
category: web
triggers: [unattended, general, unknown]
tools: [file, autopsy]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-43b9129cba2d
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Unattended

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-43b9129cba2d.json` (`TECH-F37D6A24429836CF`)
**Source validation:** `imported`

## When to use

- Unattended
- general
- Unknown

## Steps

### 1. Snooping around

Initial investigations reveal that someone accessed the user's computer during the previously specified timeframe. Whoever this someone is, it is evident they already know what to search for. Hmm. Curious. Answer the questions below What file type was searched for using the search bar in Windows Explorer? Use the RegistryExplorer tool to check the "Windows Explorer Address/Search Bars" task in Windows Forensics 1 room. .pdf* What top-secret keyword was searched for using the search bar in Window Documented artifact: Open RegistryExplorer tool then load hive NTUSER.DAT Windows Explorer Address/Search Bars: Another way to identify a user's recent activity is by looking at the paths typed in the Windows Explorer address bar or searches performed using the following registry keys, respectively. NTUSER.DAT\Software\Microsoft\Windows\CurrentVersion\Explorer\TypedPaths NTUSER.DAT\Software\Microsoft\Windows\CurrentVersion\Explorer\WordWheelQuery

**Expected:** reveal that someone accessed the user's computer during the previously specified timeframe.

### 2. Can't simply open it

Not surprisingly, they quickly found what they are looking for in a matter of minutes. Ha! They seem to have hit a snag! They needed something first before they could continue. _Note: When using the Autopsy Tool, you can speed up the load times by only selecting "Recent Activity" when configuring the Ingest settings._ Answer the questions below What is the name of the downloaded file to the Downloads folder? Use the Autopsy tool to view the "Web Downloads" artifacts. 7z2201-x64.exe* When was the

**Expected:** using Autopsy tool select data source type : logical files

### 3. Sending it outside

Uh oh. They've hit the jackpot and are now preparing to exfiltrate data outside the network. There is no way to do it via USB. So what's their other option? Answer the questions below A text file was created in the Desktop folder. How many times was this file opened? 2* When was the text file from the previous question last modified? (MM/DD/YYYY HH:MM) 11/19/2022 12:12* The contents of the file were exfiltrated to pastebin.com. What is the generated URL of the exfiltrated data? https://pastebin. Documented artifact: c:\tools>JLECmd.exe -h Description: JLECmd version {target_ip} Author: Eric Zimmerman (saericzimmerman@gmail.com) https://github.com/EricZimmerman/JLECmd Examples: JLECmd.exe -f "C:\Temp\f01b4d95cf55d32a.customDestinations-ms" --mp JLECmd.exe -f "C:\Temp\f01b4d95cf55d32a.automaticDestinations-ms" --json "D:\jsonOutput" --jsonpretty JLECmd.exe -d "C:\CustomDestinations" --csv "c:\temp" --html "c:\temp" -q JLECmd.exe -d "C:\Users\e\AppData\Roaming\Microsoft\Windows\Recent" --

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
