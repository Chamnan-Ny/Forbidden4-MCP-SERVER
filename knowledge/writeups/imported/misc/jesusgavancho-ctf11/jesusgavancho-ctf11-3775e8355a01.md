# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-7F6BCE0B13BE4F12`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Nest/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Nest/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon Port scan 445/tcp SMB 4386/tcp unknown Reporting Service V1.2 Then we can get a credit of TempUser. Port 4386: By searching Reporting Service V1.2, we can get CVE-2020-0618: RCE in SQL Server Reporting Services (SSRS) https://www.mdsec.co.uk/2020/02/cve-2020-0618-rce-in-sql-server-reporting-services-ssrs/ Since I saw that nmap was able to get at least a help menu out of the program, I tried connecting with telnet, and it worked: Then we can login to them smbclient -U TempUser //{target_ip}/Secure$ welcome2019 smbclient -U TempUser //{target_ip}/Users welcome2019 smbclient -U TempUser //{target_ip}/Data welcome2019 Let's try to crack the password firstly and check it to login the SMB or evil-winrm. But it would be not worked so we need to continue enumerating. From file:///home/wither/Templates/htb-labs/Nest/IT/Configs/NotepadPlusPlus/config.xml Code Analysis It is opening a RU

## Concept

1,Recon Port scan 445/tcp SMB 4386/tcp unknown Reporting Service V1.2 Then we can get a credit of TempUser. Port 4386: By searching Reporting Service V1.2, we can get CVE-2020-0618: RCE in SQL Server Reporting Services (SSRS) https://www.mdsec.co.uk/2020/02/cve-2020-0618-rce-in-sql-server-reporting-services-ssrs/ Since I saw that nmap was able to get at least a help menu out of the program, I tried connecting with telnet, and it worked: Then we can login to them smbclient -U TempUser //{target_ip}/Secure$ welcome2019 smbclient -U TempUser //{target_ip}/Users welcome2019 smbclient -U TempUser //{target_ip}/Data welcome2019 Let's try to crack the password firstly and check it to login the SMB or evil-winrm. But it would be not worked so we need to continue enumerating. From file:///home/wither/Templates/htb-labs/Nest/IT/Configs/NotepadPlusPlus/config.xml Code Analysis It is opening a RU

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

nmap, netcat, python, file, smbclient, crackmapexec, impacket, evil-winrm

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
smbclient -N -L //{target_ip}

        Sharename       Type      Comment
        ---------       ----      -------
        ADMIN$          Disk      Remote Admin
        C$              Disk      Default share
        Data            Disk
        IPC$            IPC       Remote IPC
        Secure$         Disk
        Users           Disk
Reconnecting with SMB1 for workgroup listing.
do_connect: Connection to {target_ip} failed (Error NT_STATUS_IO_TIMEOUT)
Unable to connect with SMB1 -- no workgroup available

Of course we can try /Data and /Users

smbclient -N //{target_ip}/users
Try "help" to get a list of possible commands.
smb: \> recurse on
smb: \> prompt off
smb: \> mget *
NT_STATUS_ACCESS_DENIED listing \Administrator\*
NT_STATUS_ACCESS_DENIED listing \C.Smith\*
NT_STATUS_ACCESS_DENIED listing \L.Frost\*
NT_STATUS_ACCESS_DENIED listing \R.Thompson\*
NT_STATUS_ACCESS_DENIED listing \TempUser\*

smbclient -N //{target_ip}/data
Try "help" to get a list of possible commands.
smb: \> recurse ON
smb: \> prompt OFF
smb: \> mget *
NT_STATUS_ACCESS_DENIED listing \IT\*
NT_STATUS_ACCESS_DENIED listing \Production\*
NT_STATUS_ACCESS_DENIED listing \Reports\*
getting file \Shared\Maintenance\Maintenance Alerts.txt of size 48 as Maintenance Alerts.txt (1.0 KiloBytes/sec) (average 1.0 KiloBytes/sec)
getting file \Shared\Templates\HR\Welcome Email.txt of size 425 as Welcome Email.txt (6.9 KiloBytes/sec) (average 4.3 KiloBytes/sec)

Maintenance Alerts.txt

There is currently no scheduled maintenance work

Welcome Email.txt

We would like to extend a warm welcome to our newest member of staff,  

You will find your home folder in the following location:
\\HTB-NEST\Users\

If you have any issues accessing specific services or workstations, please inform the
IT department and use the credentials below until all systems have been set up for you.

Username: TempUser
Password: <REDACTED_SECRET>

Thank you
HR
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

```bash
nc {target_ip} 4386

HQK Reporting Service V1.2
```

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
telnet {target_ip} 4386  
Trying {target_ip}...
Connected to {target_ip}.
Escape character is '^]'.

HQK Reporting Service V1.2

>help

This service allows users to run queries against databases using the legacy HQK format

--- AVAILABLE COMMANDS ---

LIST
SETDIR 
RUNQUERY 
DEBUG 
HELP 
>

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** smbmap -H {target_ip} -u TempUser -p welcome2019
[+] IP: {target_ip}:445        Name: {target_ip}              Status: Authenticated
        Disk                                                    Permissions     Comment
        ----                                                    -----------     -------
        ADMIN$                                                  NO ACCESS       Remote Admin
        C$                                                      NO ACCESS       Default share
        Data                                                    READ ONLY
        IPC$                                                    NO ACCESS       Remote IPC
        Secure$                                                 READ ONLY
        Users                                                   READ ONLY

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

Documented artifact:

389
c.smith
fTEzAfYDoz1YzkqhQkH6GQFYKp1XY5hm7bjOP86yYxE=

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Nest/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Nest/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
