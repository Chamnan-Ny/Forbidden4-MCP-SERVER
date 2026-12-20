---
id: challenge-walkthrough-5a44da
name: Walkthrough (dcc806)
description: 1,Recon We only get the version of the service of port 80 HttpFileServer httpd 2.3 Then we can search about the exploit of that and we would get the result Rejetto HTTP File Server (HFS) 2.3.x - Remote Command Execution (2) from exploit-db So let's try to prove the exploit script and change it from python2 to python3 But it seems not to work, so we can try another one HFS (HTTP File Server) 2.3.x - Remote Command Execution (3) Then we successfully get the shell as kostas 2, switch to SYSTEM shell The very old version of windows server !!!!
category: misc
triggers: [walkthrough, general, ctf 11]
tools: [python, file, radare2]
artifacts: []
requires: [attachment]
auto: false
trusted: false
priority: 30
network: false
validation: imported
source_playbook: jesusgavancho-ctf11-b5bc848ee425
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Walkthrough

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-b5bc848ee425.json` (`TECH-58B52468B9CBD524`)
**Source validation:** `imported`

## When to use

- Walkthrough
- general
- CTF 11

## Steps

### 1. Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT STATE SERVICE VERSION 80/tcp open http HttpFileServer httpd 2.3 |_http-title: HFS / |_http-server-header: HFS 2.3 Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

### 2. Documented command 2

Run the documented command 2 and inspect its output. Documented artifact: net user User accounts for \\OPTIMUM ------------------------------------------------------------------------------- Administrator Guest kostas

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: Host Name: OPTIMUM OS Name: Microsoft Windows Server 2012 R2 Standard OS Version: 6.3.9600 N/A Build 9600 OS Manufacturer: Microsoft Corporation OS Configuration: Standalone Server OS Build Type: Multiprocessor Free Registered Owner: Windows User

### 4. Documented command 4

Run the documented command 4 and inspect its output. Documented artifact: Running sysinfo in Meterpreter shows that the target is a Windows 2012 R2 server with x64 architecture. It would be wise to migrate to an x64 process at this point, as the default reverse_tcp shell is x32 architecture. Use the ps command to list processes, then migrate to the explorer.exe process as it is x64, using the command migrate Due to the unreliability of the local_exploit_suggester module on x64 systems, the best way forward is to do search exploit/windows/local in Metasploit and review exploits for potential target system matches. After a bit of searching and some trial and error, ms16_032_secondary_logon_handle_privesc ends up successfully creating a root shell.

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
