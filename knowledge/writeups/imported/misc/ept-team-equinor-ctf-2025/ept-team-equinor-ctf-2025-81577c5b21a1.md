# bwnfools

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-888B82251EBBC266`
> Repository: ept-team/equinor-ctf-2025
> Original path: writeups/boot2root/PotatoHead (user)/bwnfools/README.md
> Source: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/boot2root/PotatoHead%20(user)/bwnfools/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** Equinor CTF 2025
**Difficulty:** 

## Description

Initial discovery came from a quick port scan: The SMB share Backup was readable without credentials. A quick smbclient listing revealed a large inetpub.zip: I pulled the archive: After extracting, a directory tree showed a webapp named potatohead under inetpub/wwwroot: Inside the app folder I found appsettings.json containing a connection string With MSSQL reachable on the host, I wrote a Python script to connect and abuse xp_cmdshell to read the flag. Final flag: <REDACTED_FLAG>

## Concept

Initial discovery came from a quick port scan: The SMB share Backup was readable without credentials. A quick smbclient listing revealed a large inetpub.zip: I pulled the archive: After extracting, a directory tree showed a webapp named potatohead under inetpub/wwwroot: Inside the app folder I found appsettings.json containing a connection string With MSSQL reachable on the host, I wrote a Python script to connect and abuse xp_cmdshell to read the flag. Final flag: <REDACTED_FLAG>

## Objective

Reproduce the documented solution for bwnfools and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Solution
- Solution (command 2)
- Solution (command 3)

## Tools

nmap, python, file, smbclient

## Phases

### exploitation: Solution

Initial discovery came from a quick port scan: The SMB share Backup was readable without credentials. A quick smbclient listing revealed a large inetpub.zip: I pulled the archive: After extracting, a directory tree showed a webapp named potatohead under inetpub/wwwroot: Inside the app folder I found appsettings.json containing a connection string With MSSQL reachable on the host, I wrote a Python script to connect and abuse xp_cmdshell to read the flag. Final flag: <REDACTED_FLAG>

```bash
# Nmap 7.98 Initial discovery came from a quick port scan:scan initiated Sat Nov  8 14:26:56 2025 as: nmap -sV --top-ports 1000 -oN nmap_top1000.txt {target_ip}
Nmap scan report for {target_ip}
Host is up (0.038s latency).
Not shown: 993 filtered tcp ports (no-response)
PORT     STATE SERVICE       VERSION
80/tcp   open  http          Microsoft IIS httpd 10.0
135/tcp  open  msrpc         Microsoft Windows RPC
139/tcp  open  netbios-ssn   Microsoft Windows netbios-ssn
445/tcp  open  microsoft-ds?
1433/tcp open  ms-sql-s      Microsoft SQL Server 2022 16.00.4200
3389/tcp open  ms-wbt-server Microsoft Terminal Services
5985/tcp open  http          Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)
Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
# Nmap done at Sat Nov  8 14:27:10 2025 -- 1 IP address (1 host up) scanned in 14.21 seconds
```

**Expected:** revealed a large inetpub.

### exploitation: Solution (command 2)

Initial discovery came from a quick port scan: The SMB share Backup was readable without credentials. A quick smbclient listing revealed a large inetpub.zip: I pulled the archive: After extracting, a directory tree showed a webapp named potatohead under inetpub/wwwroot: Inside the app folder I found appsettings.json containing a connection string With MSSQL reachable on the host, I wrote a Python script to connect and abuse xp_cmdshell to read the flag. Final flag: <REDACTED_FLAG>

```bash
smbclient //{target_ip}/Backup -N -c "ls"
  $RECYCLE.BIN                      DHS        0  Mon Aug  4 13:30:22 2025
  inetpub.zip                         A 30882467  Fri Nov  7 13:04:46 2025
  System Volume Information         DHS        0  Tue Aug  5 13:42:00 2025

		2808063 blocks of size 4096. 2791470 blocks available
```

**Expected:** revealed a large inetpub.

### exploitation: Solution (command 3)

Initial discovery came from a quick port scan: The SMB share Backup was readable without credentials. A quick smbclient listing revealed a large inetpub.zip: I pulled the archive: After extracting, a directory tree showed a webapp named potatohead under inetpub/wwwroot: Inside the app folder I found appsettings.json containing a connection string With MSSQL reachable on the host, I wrote a Python script to connect and abuse xp_cmdshell to read the flag. Final flag: <REDACTED_FLAG>

```bash
smbclient //{target_ip}/Backup -N -c "get inetpub.zip inetpub.zip"
getting file \inetpub.zip of size 30882467 as inetpub.zip (15049.2 KiloBytes/sec) (average 15049.2 KiloBytes/sec)
```

**Expected:** revealed a large inetpub.

## Source

- Repository: `ept-team/equinor-ctf-2025`
- Path: `writeups/boot2root/PotatoHead (user)/bwnfools/README.md`
- Commit: `98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d`
- URL: https://github.com/ept-team/equinor-ctf-2025/blob/98ff144e0fb6b99be4d85ddb6eaa17aa6a81568d/writeups/boot2root/PotatoHead%20(user)/bwnfools/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
