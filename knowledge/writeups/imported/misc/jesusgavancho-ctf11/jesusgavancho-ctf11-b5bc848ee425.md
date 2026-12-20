# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-58B52468B9CBD524`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Optimum/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Optimum/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon We only get the version of the service of port 80 HttpFileServer httpd 2.3 Then we can search about the exploit of that and we would get the result Rejetto HTTP File Server (HFS) 2.3.x - Remote Command Execution (2) from exploit-db So let's try to prove the exploit script and change it from python2 to python3 But it seems not to work, so we can try another one HFS (HTTP File Server) 2.3.x - Remote Command Execution (3) Then we successfully get the shell as kostas 2, switch to SYSTEM shell The very old version of windows server !!!!

## Concept

1,Recon We only get the version of the service of port 80 HttpFileServer httpd 2.3 Then we can search about the exploit of that and we would get the result Rejetto HTTP File Server (HFS) 2.3.x - Remote Command Execution (2) from exploit-db So let's try to prove the exploit script and change it from python2 to python3 But it seems not to work, so we can try another one HFS (HTTP File Server) 2.3.x - Remote Command Execution (3) Then we successfully get the shell as kostas 2, switch to SYSTEM shell The very old version of windows server !!!!

## Objective

Reproduce the documented solution for Walkthrough and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

python, file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT   STATE SERVICE VERSION
80/tcp open  http    HttpFileServer httpd 2.3
|_http-title: HFS /
|_http-server-header: HFS 2.3
Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:
net user

User accounts for \\OPTIMUM

-------------------------------------------------------------------------------
Administrator            Guest                    kostas

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
Host Name:                 OPTIMUM
OS Name:                   Microsoft Windows Server 2012 R2 Standard
OS Version:                6.3.9600 N/A Build 9600
OS Manufacturer:           Microsoft Corporation
OS Configuration:          Standalone Server
OS Build Type:             Multiprocessor Free
Registered Owner:          Windows User

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Running sysinfo in Meterpreter shows that the target is a Windows 2012 R2 server with x64
architecture. It would be wise to migrate to an x64 process at this point, as the default
reverse_tcp shell is x32 architecture. Use the ps command to list processes, then migrate to the
explorer.exe process as it is x64, using the command migrate 
Due to the unreliability of the local_exploit_suggester module on x64 systems, the best way
forward is to do search exploit/windows/local in Metasploit and review exploits for potential
target system matches.
After a bit of searching and some trial and error, ms16_032_secondary_logon_handle_privesc
ends up successfully creating a root shell.

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Optimum/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Optimum/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
