# Windows Enumeration Cheatsheet

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C97D2B6AE4FA6E4B`
> Repository: momenbasel/htb-writeups
> Original path: resources/cheatsheets/windows-enumeration.md
> Source: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/resources/cheatsheets/windows-enumeration.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `networking`
**Platform:** Hack The Box
**Difficulty:** 

## Description

Public hack the box write-up for Windows Enumeration Cheatsheet.

## Concept

Public hack the box write-up for Windows Enumeration Cheatsheet.

## Objective

Reproduce the documented solution for Windows Enumeration Cheatsheet and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

netcat, file

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** # System info
systeminfo
hostname
[System.Environment]::OSVersion

# Architecture
$env:PROCESSOR_ARCHITECTURE

# Patches/Hotfixes
wmic qfe list
Get-HotFix

# Environment variables
set
Get-ChildItem Env:

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
# Current user
whoami
whoami /all
whoami /priv

# Local users
net user
Get-LocalUser

# Specific user
net user username

# Local groups
net localgroup
Get-LocalGroup

# Group members
net localgroup Administrators
net localgroup "Remote Desktop Users"
net localgroup "Remote Management Users"

# Domain users (if domain-joined)
net user /domain
net group /domain
net group "Domain Admins" /domain
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

```bash
# Interfaces
ipconfig /all

# Routes
route print

# Connections
netstat -ano
Get-NetTCPConnection | Where-Object {$_.State -eq "Listen"}

# ARP table
arp -a

# DNS
ipconfig /displaydns

# Firewall
netsh advfirewall show allprofiles
netsh advfirewall firewall show rule name=all

# Shares
net share
```

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
# Running processes
tasklist /v
Get-Process

# Services
net start
sc query state= all
Get-Service | Where-Object {$_.Status -eq "Running"}

# Unquoted service paths
wmic service get name,displayname,pathname,startmode | findstr /v /i "C:\Windows"

# Service permissions
sc qc ServiceName
accesschk.exe -ucqv ServiceName

# Scheduled tasks
schtasks /query /fo LIST /v
Get-ScheduledTask | Where-Object {$_.State -eq "Ready"}

# Installed programs
wmic product get name,version
Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
# Find interesting files
dir /s /b C:\*.txt 2>nul
dir /s /b C:\*.ini 2>nul
dir /s /b C:\*.config 2>nul
dir /s /b C:\*.bak 2>nul

# Search for passwords in files
findstr /si "password" *.txt *.ini *.config *.xml
findstr /spin "password" *.*

# Alternate Data Streams
dir /r

# PowerShell history
type $env:APPDATA\Microsoft\Windows\PowerShell\PSReadLine\ConsoleHost_history.txt
Get-Content (Get-PSReadLineOption).HistorySavePath

# SAM/SYSTEM backups
dir C:\Windows\System32\config\RegBack\
dir C:\Windows\repair\
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

```bash
# AutoLogon credentials
reg query "HKLM\SOFTWARE\Microsoft\Windows NT\Currentversion\Winlogon"

# Saved credentials
reg query "HKCU\Software\SimonTatham\PuTTY\Sessions" /s
reg query "HKCU\Software\ORL\WinVNC3\Password"

# AlwaysInstallElevated
reg query HKLM\SOFTWARE\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated
reg query HKCU\SOFTWARE\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated

# Stored credentials
cmdkey /list
```

## Source

- Repository: `momenbasel/htb-writeups`
- Path: `resources/cheatsheets/windows-enumeration.md`
- Commit: `a3a1efa73e3a935bc423941ac622fde48475b6c6`
- URL: https://github.com/momenbasel/htb-writeups/blob/a3a1efa73e3a935bc423941ac622fde48475b6c6/resources/cheatsheets/windows-enumeration.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
