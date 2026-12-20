---
id: challenge-tactical-detection-d06664
name: Tactical Detection
description: _You’re hired as a security engineer, and you want to make a good impression. You noticed that there’s a default ruleset available, and it has already been enabled. The SOC team seems to function, albeit not as efficiently as you might expect - then it dawns on you; the default rules just won’t cut it._ This scenario is not uncommon - in fact, a common pitfall of modern SOCs today is leaning too much on default rules and settings of the products they deploy, leaving them with security alerts that don't really add value to their security posture. Learning Objectives: In this room, we will striv
category: misc
triggers: [tactical detection, networking, unknown, tactical, detection]
tools: [curl, file]
artifacts: [.txt]
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-1bf7d540ce31
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Tactical Detection

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-1bf7d540ce31.json` (`TECH-E0344CA34A10D463`)
**Source validation:** `imported`

## When to use

- Tactical Detection
- networking
- Unknown

## Steps

### 1. Unique Threat Intel

_You stumbled upon documentation of a previous incident containing a couple of unique Indicators of Compromise (IOCs)_ Unique IOCs of previous intrusions are good examples of Threat Intel as they’re traces of the specific adversary that your environment has already faced. The inclusion of these IOCs in your detection mechanism will help spot re-intrusion of that specific adversary immediately, among others. The screenshots above are excerpts from a spreadsheet that contains IOCs that can be inte Documented artifact: title: Executable Download from Suspicious Domains status: test description: Detects download of executable types from hosts found in the IOC spreadsheet author: Mokmokmok date: 2022/08/23 modified: 2022/08/23 logsource: category: proxy detection: selection: c-uri-extension: - 'exe' r-dns: - 'bad3xe69connection.io' - 'kind4bad.com' - 'nic3connection.io' condition: selection fields: - c-uri falsepositives: - Unkown level: medium

### 2. Publicly Generated IOCs

_You’re feeling proud of yourself for being able to implement detection rules that have an immediate impact on the organization when suddenly, news broke out of a new 0-day vulnerability. Upon taking a closer look at it, you realize that your organization is directly susceptible to this vulnerability._ You don’t have to be able to experience everything in order to learn from something - you can learn from other people’s experiences or research or learnings. Analogous to that is the array of rese Documented artifact: title: Suspicious msdt.exe execution - Office Exploit id: 97a80ed7-1f3f-4d05-9ef4-65760e634f6b status: experimental description: This rule will monitor suspicious arguments passed to the msdt.exe process. These arguments are an indicator of recent Office/Msdt exploitation. references: - https://doublepulsar.com/follina-a-microsoft-office-code-execution-vulnerability-1a47fce5629e - https://twitter.com/MalwareJake/status/1531019243411623939 author: 'Matthew Brennan' tags: - a

**Expected:** (process.executable.text:*msdt.exe AND ((process.command_line.text:*invoke*) OR ((process.command_line.text:*PCWDiagnostic* AND process.command_line.text:(*ms\-msdt\:\-id* OR *ms\-msdt\:\/id*))))) ... Translating from sigma to splunk alert [Suspicious Shells Spawned by Java] alert.severity = 3 description = Detects suspicious shell spawned from Java host process (e.g. log4j exploitation) (Rule ID: 0d34ed8b-1c12-4ff2-828c-16fc860b766d) Reference: https://tdm.socprime.com/tdm/info/0 cron_schedule 

### 3. Publicly Generated IOCs (command 2)

_You’re feeling proud of yourself for being able to implement detection rules that have an immediate impact on the organization when suddenly, news broke out of a new 0-day vulnerability. Upon taking a closer look at it, you realize that your organization is directly susceptible to this vulnerability._ You don’t have to be able to experience everything in order to learn from something - you can learn from other people’s experiences or research or learnings. Analogous to that is the array of rese Documented artifact: title: Suspicious Shells Spawned by Java id: 0d34ed8b-1c12-4ff2-828c-16fc860b766d description: Detects suspicious shell spawned from Java host process (e.g. log4j exploitation) status: experimental author: Andreas Hunkeler (@Karneades), Florian Roth date: 2021/12/17 modified: 2022/08/02 tags: - attack.initial_access - attack.persistence - attack.privilege_escalation logsource: category: process_creation product: windows detection: selection: ParentImage|endswith: '\java.exe

**Expected:** (process.executable.text:*msdt.exe AND ((process.command_line.text:*invoke*) OR ((process.command_line.text:*PCWDiagnostic* AND process.command_line.text:(*ms\-msdt\:\-id* OR *ms\-msdt\:\/id*))))) ... Translating from sigma to splunk alert [Suspicious Shells Spawned by Java] alert.severity = 3 description = Detects suspicious shell spawned from Java host process (e.g. log4j exploitation) (Rule ID: 0d34ed8b-1c12-4ff2-828c-16fc860b766d) Reference: https://tdm.socprime.com/tdm/info/0 cron_schedule 

### 4. Publicly Generated IOCs (command 3)

_You’re feeling proud of yourself for being able to implement detection rules that have an immediate impact on the organization when suddenly, news broke out of a new 0-day vulnerability. Upon taking a closer look at it, you realize that your organization is directly susceptible to this vulnerability._ You don’t have to be able to experience everything in order to learn from something - you can learn from other people’s experiences or research or learnings. Analogous to that is the array of rese Documented artifact: Translating From Sigma to ElastAlert (uncoder.io) alert: - debug description: This rule will monitor suspicious arguments passed to the msdt.exe process. These arguments are an indicator of recent Office/Msdt exploitation. (Rule 97a80ed7-1f3f-4d05-9ef4-65760e634f6b). filter: - query_string: query: (process.executable.text:*msdt.exe AND ((process.command_line.text:*invoke*) OR ((process.command_line.text:*PCWDiagnostic* AND process.command_line.text:(*ms\-msdt\:\-id* OR *ms\

**Expected:** (process.executable.text:*msdt.exe AND ((process.command_line.text:*invoke*) OR ((process.command_line.text:*PCWDiagnostic* AND process.command_line.text:(*ms\-msdt\:\-id* OR *ms\-msdt\:\/id*))))) ... Translating from sigma to splunk alert [Suspicious Shells Spawned by Java] alert.severity = 3 description = Detects suspicious shell spawned from Java host process (e.g. log4j exploitation) (Rule ID: 0d34ed8b-1c12-4ff2-828c-16fc860b766d) Reference: https://tdm.socprime.com/tdm/info/0 cron_schedule 

### 5. Leveraging “Know Your Environment”: Tripwires

Start Machine One way to create immediate impact is to leverage very specific data to your advantage. Depending on the environment/organization, more often than not, there exist pieces of data that not everyone is entitled to have access to. Usually, controls are set by the IT team to limit these accesses. For example, suppose there are ultra-sensitive files your organization intends to keep secret, such as a hidden treasure map. In that case, you can set alerts for instances that the said map h Documented artifact: create a new file, activate audit object accesss policy C:\Users\Administrator>cd Desktop C:\Users\Administrator\Desktop>dir Volume in drive C has no label. Volume Serial Number is 348C-7CCF Directory of C:\Users\Administrator\Desktop 01/14/2023 08:53 PM . 01/14/2023 08:53 PM .. 01/14/2023 08:53 PM 0 Secret Document.txt 1 File(s) 0 bytes 2 Dir(s) 31,118,987,264 bytes free C:\Users\Administrator\Desktop>type "Secret Document.txt" then use eventlogviewer, after that find Secr

**Expected:** Show Split View button at the top-right of the page.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
