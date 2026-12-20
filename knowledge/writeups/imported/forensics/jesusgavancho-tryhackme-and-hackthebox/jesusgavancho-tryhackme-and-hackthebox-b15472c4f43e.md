# Windows Event Logs

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-67413697C44E1FC1`
> Repository: jesusgavancho/TryHackMe_and_HackTheBox
> Original path: Windows Event Logs.md
> Source: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Windows%20Event%20Logs.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `log_analysis`
**Platform:** Unknown
**Difficulty:** 

## Description

Per Wikipedia, "Event logs record events taking place in the execution of a system to provide an audit trail that can be used to understand the activity of the system and to diagnose problems. They are essential to understand the activities of complex systems, particularly in applications with little user interaction (such as server applications)." This definition would apply to system administrators, IT technicians, desktop engineers, etc. If the endpoint is experiencing an issue, the event logs can be queried to see any clues about what led to the issue. The operating system, by default, writes messages to these logs. As defenders (blue teamers), there is another use case for event logs. "

## Concept

Per Wikipedia, "Event logs record events taking place in the execution of a system to provide an audit trail that can be used to understand the activity of the system and to diagnose problems. They are essential to understand the activities of complex systems, particularly in applications with little user interaction (such as server applications)." This definition would apply to system administrators, IT technicians, desktop engineers, etc. If the endpoint is experiencing an issue, the event logs can be queried to see any clues about what led to the issue. The operating system, by default, writes messages to these logs. As defenders (blue teamers), there is another use case for event logs. "

## Objective

Reproduce the documented solution for Windows Event Logs and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- wevtutil.exe
- wevtutil.exe (command 2)
- Get-WinEvent
- Get-WinEvent (command 2)

## Tools

strings, file, smbclient

## Phases

### analysis: wevtutil.exe

Ok, you played around with Event Viewer. Imagine you have to sit there and manually sift through hundreds or even thousands of events (even after filtering the log). Not fun. It would be nice if you could write scripts to do this work for you. We will explore some tools that will allow you to query event logs via the command line and/or PowerShell. Let's look at wevtutil.exe first. Per Microsoft, the wevtutil.exe tool "enables you to retrieve information about event logs and publishers. You can

Documented artifact:
Windows PowerShell
Copyright (C) Microsoft Corporation. All rights reserved.

PS C:\Users\Administrator> wevtutil.exe el | Measure-Object

Count    : 1071
Average  :
Sum      :
Maximum  :
Minimum  :
Property :

### analysis: wevtutil.exe (command 2)

Ok, you played around with Event Viewer. Imagine you have to sit there and manually sift through hundreds or even thousands of events (even after filtering the log). Not fun. It would be nice if you could write scripts to do this work for you. We will explore some tools that will allow you to query event logs via the command line and/or PowerShell. Let's look at wevtutil.exe first. Per Microsoft, the wevtutil.exe tool "enables you to retrieve information about event logs and publishers. You can

Documented artifact:
PS C:\Users\Administrator> wevtutil qe Application /c:3 /rd:true /f:text
Event[0]:
  Log Name: Application
  Source: Microsoft-Windows-Security-SPP
  Date: 2022-09-04T17:59:13.095
  Event ID: 16384
  Task: N/A
  Level: Information
  Opcode: N/A
  Keyword: Classic
  User: N/A
  User Name: N/A
  Computer: WIN-1O0UJBNP9G7
  Description:
Successfully scheduled Software Protection service for re-start at 2022-09-12T00:51:13Z. Reason: RulesEngine.

Event[1]:
  Log Name: Application
  Source: Microsoft-Windows-Security-SPP
  Date: 2022-09-04T17:58:20.078
  Event ID: 16394
  Task: N/A
  Level: Information
  Opcode: N/A
  Keyword: Classic
  User: N/A
  User Name: N/A
  Computer: WIN-1O0UJBNP9G7
  Description:
Offline downlevel migration succeeded.

Event[2]:
  Log Name: Application
  Source: Desktop Window Manager
  Date: 2022-09-04T17:54:48.465
  Event ID: 9027
  Task: N/A
  Level: Information
  Opcode: N/A
  Keyword: Classic
  User: N/A
  User Name: N/A
  Computer: WIN-1

### analysis: Get-WinEvent

On to the next tool. Now we'll examine a PowerShell cmdlet called Get-WinEvent. Per Microsoft, the Get-WinEvent cmdlet "gets events from event logs and event tracing log files on local and remote computers." A more detailed explanation: Note: The Get-WinEvent cmdlet replaces the Get-EventLog cmdlet. As with any new tool, in this case that tool is a PowerShell cmdlet; it's good practice to read the Get-Help documentation to become acquainted with its capabilities. Please refer to the Get-Help inf

Documented artifact:
Get-WinEvent -FilterHashtable @{LogName='Microsoft-Windows-PowerShell/Operational'; ID=4104} | Select-Object -Property Message | Select-String -Pattern 'SecureString'

### analysis: Get-WinEvent (command 2)

On to the next tool. Now we'll examine a PowerShell cmdlet called Get-WinEvent. Per Microsoft, the Get-WinEvent cmdlet "gets events from event logs and event tracing log files on local and remote computers." A more detailed explanation: Note: The Get-WinEvent cmdlet replaces the Get-EventLog cmdlet. As with any new tool, in this case that tool is a PowerShell cmdlet; it's good practice to read the Get-Help documentation to become acquainted with its capabilities. Please refer to the Get-Help inf

Documented artifact:
Microsoft-Windows-Containers-Wcifs/Operational
Circular             1052672           0 Microsoft-Windows-Containers-Wcnfs/Operational
Circular             1052672           0 Microsoft-Windows-CoreApplication/Operational
Circular             1052672           0 Microsoft-Windows-CorruptedFileRecovery-Client/Operational
Circular             1052672           0 Microsoft-Windows-CorruptedFileRecovery-Server/Operational
Circular             1052672           0 Microsoft-Windows-Crypto-DPAPI/BackUpKeySvc
Circular             1052672             Microsoft-Windows-Crypto-DPAPI/Debug
Circular             1052672          48 Microsoft-Windows-Crypto-DPAPI/Operational
Circular             1052672             Microsoft-Windows-Crypto-NCrypt/Operational
Circular             1052672           0 Microsoft-Windows-DAL-Provider/Operational
Circular             1052672           6 Microsoft-Windows-DataIntegrityScan/Admin
Circular             1052672           0 Microsoft-Windo

### analysis: Get-WinEvent (command 3)

On to the next tool. Now we'll examine a PowerShell cmdlet called Get-WinEvent. Per Microsoft, the Get-WinEvent cmdlet "gets events from event logs and event tracing log files on local and remote computers." A more detailed explanation: Note: The Get-WinEvent cmdlet replaces the Get-EventLog cmdlet. As with any new tool, in this case that tool is a PowerShell cmdlet; it's good practice to read the Get-Help documentation to become acquainted with its capabilities. Please refer to the Get-Help inf

Documented artifact:
PS C:\Users\Administrator> Get-WinEvent -ListProvider *Powershell*

Name     : PowerShell
LogLinks : {Windows PowerShell}
Opcodes  : {}
Tasks    : {Engine Health
           , Command Health
           , Provider Health
           , Engine Lifecycle
           ...}

Name     : Microsoft-Windows-PowerShell
LogLinks : {Microsoft-Windows-PowerShell/Operational, Microsoft-Windows-PowerShell/Analytic,
           Microsoft-Windows-PowerShell/Debug, Microsoft-Windows-PowerShell/Admin}
Opcodes  : {win:Start, win:Stop, Open, Close...}
Tasks    : {CreateRunspace, ExecuteCommand, Serialization, Powershell-Console-Startup...}

Name     : Microsoft-Windows-PowerShell-DesiredStateConfiguration-FileDownloadManager
LogLinks : {Microsoft-Windows-PowerShell-DesiredStateConfiguration-FileDownloadManager/Operational,
           Microsoft-Windows-PowerShell-DesiredStateConfiguration-FileDownloadManager/Analytic,
           Microsoft-Windows-PowerShell-DesiredStateConfiguration-FileDow

### analysis: XPath Queries

Now we will examine filtering events with XPath. The W3C created XPath (or XML Path Language). The Windows Event Log supports a subset of XPath 1.0. Below is an example XPath query along with its explanation: Based on the docs.microsoft.com, an XPath event query starts with '*' or 'Event'. The above screenshot confirms this. But how do we construct the rest of the query? Luckily the Event Viewer can help us with that. Let's create an XPath query for the same event from the previous section. Note

Documented artifact:
Get-WinEvent -LogName Application -FilterXPath '*/System/Provider[@Name="WLMS"]'

### analysis: XPath Queries (command 2)

Now we will examine filtering events with XPath. The W3C created XPath (or XML Path Language). The Windows Event Log supports a subset of XPath 1.0. Below is an example XPath query along with its explanation: Based on the docs.microsoft.com, an XPath event query starts with '*' or 'Event'. The above screenshot confirms this. But how do we construct the rest of the query? Luckily the Event Viewer can help us with that. Let's create an XPath query for the same event from the previous section. Note

Documented artifact:
PS C:\Users\Administrator> Get-WinEvent -LogName Security -FilterXPath '*/EventData/Data[@Name="TargetUserName"]="Sam" and */System/EventID=4720'

   ProviderName: Microsoft-Windows-Security-Auditing

TimeCreated                     Id LevelDisplayName Message
-----------                     -- ---------------- -------
12/17/2020 1:57:14 PM         4720 Information      A user account was created....
12/17/2020 1:56:58 PM         4720 Information      A user account was created....

### analysis: Putting theory into practice

Note: To successfully answer the questions below, you may need to search online for more information. The next scenarios/questions are based on the external event log file titled merged.evtx found on the Desktop. You can use any of the aforementioned tools to answer the questions below. Scenario 1 (Questions 1 & 2): The server admins have made numerous complaints to Management regarding PowerShell being blocked in the environment. Management finally approved the usage of PowerShell within the en

Documented artifact:
PS C:\Users\Administrator> Get-WinEvent -Path C:\Users\Administrator\Desktop\merged.evtx -FilterXPath '*/System/EventID=400'

   ProviderName: PowerShell

TimeCreated                     Id LevelDisplayName Message
-----------                     -- ---------------- -------
12/18/2020 7:50:33 AM          400 Information      Engine state is changed from None to Available. ...
12/18/2020 7:48:45 AM          400 Information      Engine state is changed from None to Available. ...
12/18/2020 7:48:45 AM          400 Information      Engine state is changed from None to Available. ...
12/18/2020 7:48:43 AM          400 Information      Engine state is changed from None to Available. ...
12/18/2020 7:48:42 AM          400 Information      Engine state is changed from None to Available. ...
12/18/2020 7:43:49 AM          400 Information      Engine state is changed from None to Available. ...
12/18/2020 7:43:28 AM          400 Information      Engine state is changed fr

### analysis: Putting theory into practice (command 2)

Note: To successfully answer the questions below, you may need to search online for more information. The next scenarios/questions are based on the external event log file titled merged.evtx found on the Desktop. You can use any of the aforementioned tools to answer the questions below. Scenario 1 (Questions 1 & 2): The server admins have made numerous complaints to Management regarding PowerShell being blocked in the environment. Management finally approved the usage of PowerShell within the en

Documented artifact:
PS C:\Users\Administrator> Get-WinEvent -Path C:\Users\Administrator\Desktop\merged.evtx -FilterXPath "*/System/EventID=4104 and */EventData/Data[@Name='scriptblocktext']"

   ProviderName: Microsoft-Windows-PowerShell

TimeCreated                     Id LevelDisplayName Message
-----------                     -- ---------------- -------
12/18/2020 7:50:08 AM         4104 Verbose          Creating Scriptblock text (1 of 1):...
12/18/2020 7:48:56 AM         4104 Verbose          Creating Scriptblock text (1 of 1):...
12/18/2020 7:48:56 AM         4104 Verbose          Creating Scriptblock text (1 of 1):...
12/18/2020 7:48:45 AM         4104 Verbose          Creating Scriptblock text (1 of 1):...
12/18/2020 7:48:45 AM         4104 Verbose          Creating Scriptblock text (1 of 1):...
12/18/2020 7:48:45 AM         4104 Warning          Creating Scriptblock text (4 of 4):...
12/18/2020 7:48:45 AM         4104 Warning          Creating Scriptblock text (3 of 4):...

## Source

- Repository: `jesusgavancho/TryHackMe_and_HackTheBox`
- Path: `Windows Event Logs.md`
- Commit: `79a1966038832fba66dd39cfa0d8a08622530192`
- URL: https://github.com/jesusgavancho/TryHackMe_and_HackTheBox/blob/79a1966038832fba66dd39cfa0d8a08622530192/Windows%20Event%20Logs.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
