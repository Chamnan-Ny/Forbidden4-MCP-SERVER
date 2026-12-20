# Tactical Detection

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E0344CA34A10D463`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Tactical Detection.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Tactical%20Detection.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Unknown
**Difficulty:** medium

## Description

_You’re hired as a security engineer, and you want to make a good impression. You noticed that there’s a default ruleset available, and it has already been enabled. The SOC team seems to function, albeit not as efficiently as you might expect - then it dawns on you; the default rules just won’t cut it._ This scenario is not uncommon - in fact, a common pitfall of modern SOCs today is leaning too much on default rules and settings of the products they deploy, leaving them with security alerts that don't really add value to their security posture. Learning Objectives: In this room, we will strive to understand the mindset behind choosing a tactical approach in alerting and detecting threats, I

## Concept

_You’re hired as a security engineer, and you want to make a good impression. You noticed that there’s a default ruleset available, and it has already been enabled. The SOC team seems to function, albeit not as efficiently as you might expect - then it dawns on you; the default rules just won’t cut it._ This scenario is not uncommon - in fact, a common pitfall of modern SOCs today is leaning too much on default rules and settings of the products they deploy, leaving them with security alerts that don't really add value to their security posture. Learning Objectives: In this room, we will strive to understand the mindset behind choosing a tactical approach in alerting and detecting threats, I

## Objective

Reproduce the documented solution for Tactical Detection and recover the flag.

## Prerequisites

- Start Machine One way to create immediate impact is to leverage very specific data to your advantage. Depending on the environment/organization, more often than not, there exist pieces of data that not everyone is entitled to have access to. Usually, controls are set by the IT team to limit these accesses. For example, suppose there are ultra-sensitive files your organization intends to keep secre

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Unique Threat Intel
- Publicly Generated IOCs
- Publicly Generated IOCs (command 2)
- Publicly Generated IOCs (command 3)

## Tools

curl, file

## Phases

### analysis: Unique Threat Intel

_You stumbled upon documentation of a previous incident containing a couple of unique Indicators of Compromise (IOCs)_ Unique IOCs of previous intrusions are good examples of Threat Intel as they’re traces of the specific adversary that your environment has already faced. The inclusion of these IOCs in your detection mechanism will help spot re-intrusion of that specific adversary immediately, among others. The screenshots above are excerpts from a spreadsheet that contains IOCs that can be inte

Documented artifact:
title: Executable Download from Suspicious Domains
status: test
description: Detects download of executable types from hosts found in the IOC spreadsheet
author: Mokmokmok
date: 2022/08/23
modified: 2022/08/23
logsource:
  category: proxy
detection:
  selection:
    c-uri-extension:
      - 'exe'
    r-dns:
      - 'bad3xe69connection.io'
      - 'kind4bad.com'
      - 'nic3connection.io'
  condition: selection
fields:
  - c-uri
falsepositives:
  - Unkown
level: medium

### analysis: Publicly Generated IOCs

_You’re feeling proud of yourself for being able to implement detection rules that have an immediate impact on the organization when suddenly, news broke out of a new 0-day vulnerability. Upon taking a closer look at it, you realize that your organization is directly susceptible to this vulnerability._ You don’t have to be able to experience everything in order to learn from something - you can learn from other people’s experiences or research or learnings. Analogous to that is the array of rese

Documented artifact:
title: Suspicious msdt.exe execution - Office Exploit
id: 97a80ed7-1f3f-4d05-9ef4-65760e634f6b
status: experimental
description: This rule will monitor suspicious arguments passed to the msdt.exe process. These arguments are an indicator of recent Office/Msdt exploitation. 
references:
    - https://doublepulsar.com/follina-a-microsoft-office-code-execution-vulnerability-1a47fce5629e
    - https://twitter.com/MalwareJake/status/1531019243411623939
author: 'Matthew Brennan'
tags:
    - attack.execution
logsource:
    category: process_creation
    product: windows
detection:

    selection1:
      Image|endswith:
        - 'msdt.exe'
    selection2:
      CommandLine|contains:
        - 'PCWDiagnostic'
    selection3:
      CommandLine|contains:
        - 'ms-msdt:-id'
        - 'ms-msdt:/id'

    selection4:
      CommandLine|contains:
        - 'invoke'
    condition: selection1 and (selection4 or (selection2 and selection3))
falsepositives:
  - Unknown
level: h

**Expected:** (process.executable.text:*msdt.exe AND ((process.command_line.text:*invoke*) OR ((process.command_line.text:*PCWDiagnostic* AND process.command_line.text:(*ms\-msdt\:\-id* OR *ms\-msdt\:\/id*)))))
...
Translating from sigma to splunk alert

[Suspicious Shells Spawned by Java]
alert.severity = 3
description = Detects suspicious shell spawned from Java host process (e.g. log4j exploitation) (Rule ID: 0d34ed8b-1c12-4ff2-828c-16fc860b766d) Reference: https://tdm.socprime.com/tdm/info/0
cron_schedule = 0 * * * *
disabled = 1
is_scheduled = 1
is_visible = 1
dispatch.earliest_time = -60m@m
dispatch.latest_time = now
search = source="WinEventLog:*" AND (ParentImage="*\\java.exe" AND (Image="*\\sh.exe" OR Image="*\\bash.exe" OR Image="*\\powershell.exe" OR Image="*\\pwsh.exe" OR Image="*\\schtasks.exe" OR Image="*\\certutil.exe" OR Image="*\\whoami.exe" OR Image="*\\bitsadmin.exe" OR Image="*\\wscript.exe" OR Image="*\\cscript.exe" OR Image="*\\scrcons.exe" OR Image="*\\regsvr32.exe" OR Image="*\\hh.exe" OR Image="*\\wmic.exe" OR Image="*\\mshta.exe" OR Image="*\\rundll32.exe" OR Image="*\\forfiles.exe" OR Image="*\\scriptrunner.exe" OR Image="*\\mftrace.exe" OR Image="*\\AppVLP.exe" OR Ima

### analysis: Publicly Generated IOCs (command 2)

_You’re feeling proud of yourself for being able to implement detection rules that have an immediate impact on the organization when suddenly, news broke out of a new 0-day vulnerability. Upon taking a closer look at it, you realize that your organization is directly susceptible to this vulnerability._ You don’t have to be able to experience everything in order to learn from something - you can learn from other people’s experiences or research or learnings. Analogous to that is the array of rese

Documented artifact:
title: Suspicious Shells Spawned by Java
id: 0d34ed8b-1c12-4ff2-828c-16fc860b766d
description: Detects suspicious shell spawned from Java host process (e.g. log4j exploitation)
status: experimental
author: Andreas Hunkeler (@Karneades), Florian Roth
date: 2021/12/17
modified: 2022/08/02
tags:
    - attack.initial_access
    - attack.persistence
    - attack.privilege_escalation
logsource:
    category: process_creation
    product: windows
detection:
    selection:
        ParentImage|endswith: '\java.exe'
        Image|endswith:
            - '\sh.exe'
            - '\bash.exe'
            - '\powershell.exe'
            - '\pwsh.exe'
            - '\schtasks.exe'
            - '\certutil.exe'
            - '\whoami.exe'
            - '\bitsadmin.exe'
            - '\wscript.exe'
            - '\cscript.exe'
            - '\scrcons.exe'
            - '\regsvr32.exe'
            - '\hh.exe'
            - '\wmic.exe'        # https://app.any.run/tasks/c903e9c8-035

**Expected:** (process.executable.text:*msdt.exe AND ((process.command_line.text:*invoke*) OR ((process.command_line.text:*PCWDiagnostic* AND process.command_line.text:(*ms\-msdt\:\-id* OR *ms\-msdt\:\/id*)))))
...
Translating from sigma to splunk alert

[Suspicious Shells Spawned by Java]
alert.severity = 3
description = Detects suspicious shell spawned from Java host process (e.g. log4j exploitation) (Rule ID: 0d34ed8b-1c12-4ff2-828c-16fc860b766d) Reference: https://tdm.socprime.com/tdm/info/0
cron_schedule = 0 * * * *
disabled = 1
is_scheduled = 1
is_visible = 1
dispatch.earliest_time = -60m@m
dispatch.latest_time = now
search = source="WinEventLog:*" AND (ParentImage="*\\java.exe" AND (Image="*\\sh.exe" OR Image="*\\bash.exe" OR Image="*\\powershell.exe" OR Image="*\\pwsh.exe" OR Image="*\\schtasks.exe" OR Image="*\\certutil.exe" OR Image="*\\whoami.exe" OR Image="*\\bitsadmin.exe" OR Image="*\\wscript.exe" OR Image="*\\cscript.exe" OR Image="*\\scrcons.exe" OR Image="*\\regsvr32.exe" OR Image="*\\hh.exe" OR Image="*\\wmic.exe" OR Image="*\\mshta.exe" OR Image="*\\rundll32.exe" OR Image="*\\forfiles.exe" OR Image="*\\scriptrunner.exe" OR Image="*\\mftrace.exe" OR Image="*\\AppVLP.exe" OR Ima

### analysis: Publicly Generated IOCs (command 3)

_You’re feeling proud of yourself for being able to implement detection rules that have an immediate impact on the organization when suddenly, news broke out of a new 0-day vulnerability. Upon taking a closer look at it, you realize that your organization is directly susceptible to this vulnerability._ You don’t have to be able to experience everything in order to learn from something - you can learn from other people’s experiences or research or learnings. Analogous to that is the array of rese

Documented artifact:
Translating From Sigma to ElastAlert (uncoder.io)
alert:
- debug
description: This rule will monitor suspicious arguments passed to the msdt.exe process.
  These arguments are an indicator of recent Office/Msdt exploitation. (Rule 97a80ed7-1f3f-4d05-9ef4-65760e634f6b).
filter:
- query_string:
    query: (process.executable.text:*msdt.exe AND ((process.command_line.text:*invoke*)
      OR ((process.command_line.text:*PCWDiagnostic* AND process.command_line.text:(*ms\-msdt\:\-id*
      OR *ms\-msdt\:\/id*)))))
index: winlogbeat-*
name: suspicious_msdt_exe_execution___office_exploit
priority: 2
realert:
  minutes: 0
type: any

**Expected:** (process.executable.text:*msdt.exe AND ((process.command_line.text:*invoke*) OR ((process.command_line.text:*PCWDiagnostic* AND process.command_line.text:(*ms\-msdt\:\-id* OR *ms\-msdt\:\/id*)))))
...
Translating from sigma to splunk alert

[Suspicious Shells Spawned by Java]
alert.severity = 3
description = Detects suspicious shell spawned from Java host process (e.g. log4j exploitation) (Rule ID: 0d34ed8b-1c12-4ff2-828c-16fc860b766d) Reference: https://tdm.socprime.com/tdm/info/0
cron_schedule = 0 * * * *
disabled = 1
is_scheduled = 1
is_visible = 1
dispatch.earliest_time = -60m@m
dispatch.latest_time = now
search = source="WinEventLog:*" AND (ParentImage="*\\java.exe" AND (Image="*\\sh.exe" OR Image="*\\bash.exe" OR Image="*\\powershell.exe" OR Image="*\\pwsh.exe" OR Image="*\\schtasks.exe" OR Image="*\\certutil.exe" OR Image="*\\whoami.exe" OR Image="*\\bitsadmin.exe" OR Image="*\\wscript.exe" OR Image="*\\cscript.exe" OR Image="*\\scrcons.exe" OR Image="*\\regsvr32.exe" OR Image="*\\hh.exe" OR Image="*\\wmic.exe" OR Image="*\\mshta.exe" OR Image="*\\rundll32.exe" OR Image="*\\forfiles.exe" OR Image="*\\scriptrunner.exe" OR Image="*\\mftrace.exe" OR Image="*\\AppVLP.exe" OR Ima

### analysis: Leveraging “Know Your Environment”: Tripwires

Start Machine One way to create immediate impact is to leverage very specific data to your advantage. Depending on the environment/organization, more often than not, there exist pieces of data that not everyone is entitled to have access to. Usually, controls are set by the IT team to limit these accesses. For example, suppose there are ultra-sensitive files your organization intends to keep secret, such as a hidden treasure map. In that case, you can set alerts for instances that the said map h

Documented artifact:
create a new file, activate audit object accesss policy 

C:\Users\Administrator>cd Desktop

C:\Users\Administrator\Desktop>dir
 Volume in drive C has no label.
 Volume Serial Number is 348C-7CCF

 Directory of C:\Users\Administrator\Desktop

01/14/2023  08:53 PM              .
01/14/2023  08:53 PM              ..
01/14/2023  08:53 PM                 0 Secret Document.txt
               1 File(s)              0 bytes
               2 Dir(s)  31,118,987,264 bytes free

C:\Users\Administrator\Desktop>type "Secret Document.txt"

then use eventlogviewer, after that find Secret

An attempt was made to access an object.

Subject:
	Security ID:		S-1-5-21-2936880785-3464050833-968612378-500
	Account Name:		Administrator
	Account Domain:		WIN-3LJ820FS05A
	Logon ID:		0x37D35

Object:
	Object Server:		Security
	Object Type:		File
	Object Name:		C:\Users\Administrator\Desktop\Secret Document.txt
	Handle ID:		0x1a80
	Resource Attributes:	S:AI

Process Information:
	Process ID

**Expected:** Show Split View button at the top-right of the page.

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Tactical Detection.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Tactical%20Detection.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
