# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-111E106708FC7E89`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Access/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Access/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon Page check It seems like nothing here. ftp service In this place, we can use https://www.mdbopener.com/ to check the mdb file or use mdbtools to check it. Press the auth user and check the database Then we can get the certification admin” and “access4u@security” So let's continue to check the zip file and use the access4u@security as the password, we can successfully get the file Access Control.pst Like the database, there are many ways to get to this data. I’ll convert it to mbox format using readpst (apt install readpst): readpst Access\ Control.pst So I guess we can use security:4Cc3ssC0ntr0ller to the service telnet Then we can get the shell of user security I’m particularly interested in: C:\Windows\System32\runas.exe#..\..\..\Windows\System32\runas.exeC:\ZKTeco\ZKAccess3.5G/user:ACCESS\Administrator /savecred It’s a bit jumbled, but I see that it’s calling runas and using t

## Concept

1,Recon Page check It seems like nothing here. ftp service In this place, we can use https://www.mdbopener.com/ to check the mdb file or use mdbtools to check it. Press the auth user and check the database Then we can get the certification admin” and “access4u@security” So let's continue to check the zip file and use the access4u@security as the password, we can successfully get the file Access Control.pst Like the database, there are many ways to get to this data. I’ll convert it to mbox format using readpst (apt install readpst): readpst Access\ Control.pst So I guess we can use security:4Cc3ssC0ntr0ller to the service telnet Then we can get the shell of user security I’m particularly interested in: C:\Windows\System32\runas.exe#..\..\..\Windows\System32\runas.exeC:\ZKTeco\ZKAccess3.5G/user:ACCESS\Administrator /savecred It’s a bit jumbled, but I see that it’s calling runas and using t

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

netcat, file, john

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT   STATE SERVICE VERSION
21/tcp open  ftp     Microsoft ftpd
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
|_Can't get directory listing: PASV failed: 425 Cannot open data connection.
| ftp-syst: 
|_  SYST: Windows_NT
23/tcp open  telnet?
80/tcp open  http    Microsoft IIS httpd 7.5
|_http-server-header: Microsoft-IIS/7.5
|_http-title: MegaCorp
| http-methods: 
|_  Potentially risky methods: TRACE
Service Info: OS: Windows; CPE: cpe:/o:microsoft:windows

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** But seems like nothing of web-contents

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

**Expected:** MS09-042: Vulnerability in Telnet could allow remote code execution

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

Documented artifact:
Then we can get 2 files
backup.mdb Access Control.zip

PS:in this place, must use binary mode
For binary files like .mdb, this can lead to corrupted file contents. ASCII mode automatically converts line breaks (\n) to a platform-dependent format (such as \r\n on Windows), but this can corrupt the structure of binary files.

To ensure that the file transfer was correct, re-download the file using binary mode.

use status to check the mode
and if you want to change into binary, just in the ftp shell command binary

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

```bash
file Access\ Control.pst
Access Control.pst: Microsoft Outlook email folder (>=2003)
```

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
Hi there,

 

The password for the “security” account has been changed to 4Cc3ssC0ntr0ller.  Please ensure this is passed on to your engineers.

 

Regards,

John

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Access/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Access/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
