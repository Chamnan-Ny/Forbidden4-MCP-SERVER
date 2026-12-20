# Strange old package WU

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-9C0167BF3C9631AA`
> Repository: BreizhCTF/breizhctf-2025
> Original path: forensic/strange-old-package/solve/WRITEUP.md
> Source: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/forensic/strange-old-package/solve/WRITEUP.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: forensics

**Category:** `forensics`
**Subcategory:** `registry_analysis`
**Platform:** EventData:
**Difficulty:** 

## Description

Public eventdata: write-up for Strange old package WU.

## Concept

Public eventdata: write-up for Strange old package WU.

## Objective

Reproduce the documented solution for Strange old package WU and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

file, binwalk

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
┌──(shaym㉿LAPTOP)-[/mnt/d/Download/filesystem_extract]
└─$ ls
System32 Users

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
ls System32/winevt/Logs/ | grep -i sysmon
Microsoft-Windows-Sysmon%4Operational.evtx
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Event:
  EventData:
    Contents: '-'
    CreationUtcTime: 2025-02-17 21:38:12.324
    Hash: SHA1=886B4DC38C4D2B65027CD6003224E94BC3E072A3,MD5=EBDA7C4891EFC7393AD49CBD496813C4,SHA256=12ACA483B10420A5B9ACEFFF66EB6618C2BD132907F4A236EB91223ACC1DCB40,IMPHASH=9D36299141DAB99FCB6BA060F8918CAE
    Image: C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe
    ProcessGuid: 50600C91-AC4A-67B3-5C10-000000000500
    ProcessId: 11076
    RuleName: '-'
    TargetFilename: C:\Users\user\Downloads\stordiag.exe

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Event:
  EventData:
    CreationUtcTime: 2025-02-17 21:38:53.975
    Image: C:\Users\user\Downloads\stordiag.exe
    ProcessGuid: 50600C91-AC6D-67B3-6A10-000000000500
    ProcessId: 9200
    RuleName: '-'
    TargetFilename: C:\Users\user\AppData\Local\Temp\7zS0F3BF694\init.bat

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:
Event:
  EventData:
    CommandLine: C:\WINDOWS\system32\cmd.exe /c ""C:\Users\user\AppData\Local\Temp\7zS0F3BF694\init.bat" dhcyBhIGh1ZW1vdGV0IHZ2UgYm90=="
    Company: Microsoft Corporation
    CurrentDirectory: C:\Users\user\AppData\Local\Temp\7zS0F3BF694\
    Description: Windows Command Processor
    FileVersion: 10.0.26100.3037 (WinBuild.160101.0800)
    Hashes: SHA1=0A028C4F9D40C026296756392F9CCCEB140CE5FC,MD5=ACB66CCB42309485BFABAEB451BEA7A2,SHA256=7B8EA863842198D3D7AF42CE50522E48A8EC0408686D1FB61F936A3DD705560B,IMPHASH=BE5FE55C893B88990C7EF4473D901CAF
    Image: C:\Windows\SysWOW64\cmd.exe
    IntegrityLevel: High
    LogonGuid: 50600C91-28E2-67B3-7ECE-120500000000
    LogonId: '0x512ce7e'
    OriginalFileName: Cmd.Exe
    ParentCommandLine: '"C:\Users\user\Downloads\stordiag.exe" '
    ParentImage: C:\Users\user\Downloads\stordiag.exe
    ParentProcessGuid: 50600C91-AC6D-67B3-6A10-000000000500
    ParentProcessId: 9200
    ParentUser: DESKTOP-3INIT56\user
    ProcessGuid: 50600C91-AC6E-67B3-6B10-000000000500
    ProcessId: 5596

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Event:
  EventData:
    CommandLine: reg  add "HKCU\Software\StorDiag" /v SHLCD /t REG_SZ /d "ZW1vdGV0IHdhcyBhIGh1Z2UgYm90" /f
    Company: Microsoft Corporation
    CurrentDirectory: C:\Users\user\AppData\Local\Temp\7zS0F3BF694\
    Description: Registry Console Tool
    FileVersion: 10.0.26100.1882 (WinBuild.160101.0800)
    Hashes: SHA1=69A3B34171B2C67634BA817E9EB078C029E04AE5,MD5=5463489622EB68D6407C5760360E4C15,SHA256=291234BEB09EA8C1A8CAFD6F92EA14ADAF0DFFDCDADAFE823ECFB7C96E39DC53,IMPHASH=84150390DAEDD6936B30827BE712548C
    Image: C:\Windows\SysWOW64\reg.exe
    IntegrityLevel: High
    LogonGuid: 50600C91-28E2-67B3-7ECE-120500000000
    LogonId: '0x512ce7e'
    OriginalFileName: reg.exe
    ParentCommandLine: C:\WINDOWS\system32\cmd.exe /c ""C:\Users\user\AppData\Local\Temp\7zS0F3BF694\init.bat" dhcyBhIGh1ZW1vdGV0IHZ2UgYm90=="
    ParentImage: C:\Windows\SysWOW64\cmd.exe
    ParentProcessGuid: 50600C91-AC6E-67B3-6B10-000000000500
    ParentProcessId: 5596

## Source

- Repository: `BreizhCTF/breizhctf-2025`
- Path: `forensic/strange-old-package/solve/WRITEUP.md`
- Commit: `a01a4f3b2a3c6df7f89a9176078272046fc1e118`
- URL: https://github.com/BreizhCTF/breizhctf-2025/blob/a01a4f3b2a3c6df7f89a9176078272046fc1e118/forensic/strange-old-package/solve/WRITEUP.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
