# Walkthrough

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-323B8CCCF47B9917`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Easy/Netmon/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Netmon/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `general`
**Platform:** CTF 11
**Difficulty:** 

## Description

1,Recon To be honest, when I found the port 445 service and the version of system Microsoft Windows Server 2008 R2 - 2012 microsoft-ds I can only think about EternalBlue.But it seems like no vulner here. Page check port 80 Now that I have creds, I can try to log in. Unfortunately, trying the creds from the bak file returns: However, on thinking a minute, the creds are from the backup of an old file, and end in “2018”. I’ll try 2019, and it works, bringing me to the PRTG dashboard for System Administrator: By searching the version of PRTG PRTG Network Monitor 18.2.38 - (Authenticated) Remote Code Execution There is a blog about command injection in PTRG https://codewatch.org/2018/06/25/prtg-18-2-39-command-injection-vulnerability/ I’ll follow the post, and go to Setup > Account Settings > Notifications: On the very right, I’ll hit the plus, and then “Add new notification”. Leaving everyth

## Concept

1,Recon To be honest, when I found the port 445 service and the version of system Microsoft Windows Server 2008 R2 - 2012 microsoft-ds I can only think about EternalBlue.But it seems like no vulner here. Page check port 80 Now that I have creds, I can try to log in. Unfortunately, trying the creds from the bak file returns: However, on thinking a minute, the creds are from the backup of an old file, and end in “2018”. I’ll try 2019, and it works, bringing me to the PRTG dashboard for System Administrator: By searching the version of PRTG PRTG Network Monitor 18.2.38 - (Authenticated) Remote Code Execution There is a blog about command injection in PTRG https://codewatch.org/2018/06/25/prtg-18-2-39-command-injection-vulnerability/ I’ll follow the post, and go to Setup > Account Settings > Notifications: On the very right, I’ll hit the plus, and then “Add new notification”. Leaving everyth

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

file, radare2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

**Expected:** PORT      STATE SERVICE      VERSION
21/tcp    open  ftp          Microsoft ftpd
| ftp-syst: 
|_  SYST: Windows_NT
| ftp-anon: Anonymous FTP login allowed (FTP code 230)
| 02-02-19  11:18PM                 1024 .rnd
| 02-25-19  09:15PM                 inetpub
| 07-16-16  08:18AM                 PerfLogs
| 02-25-19  09:56PM                 Program Files
| 02-02-19  11:28PM                 Program Files (x86)
| 02-03-19  07:08AM                 Users
|_11-10-23  09:20AM                 Windows
80/tcp    open  http         Indy httpd 18.1.37.13946 (Paessler PRTG bandwidth monitor)
|_http-server-header: PRTG/18.1.37.13946
|_http-trane-info: Problem with XML parsing of /evox/about
| http-title: Welcome | PRTG Network Monitor (NETMON)
|_Requested resource was /index.htm
135/tcp   open  msrpc        Microsoft Windows RPC
139/tcp   open  netbios-ssn  Microsoft Windows netbios-ssn
445/tcp   open  microsoft-ds Microsoft Windows Server 2008 R2 - 2012 microsoft-ds
5985/tcp  open  http         Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)
|_http-server-header: Microsoft-HTTPAPI/2.0
|_http-title: Not Found
47001/tcp open  http         Microsoft HTTPAPI httpd 2.0 (SSDP/UPn

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

Documented artifact:

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:

              
              PrTg@dmin2018

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

**Expected:** smbmap -H {target_ip} -u anon -p "p3nT3st\!"

    ________  ___      ___  _______   ___      ___       __         _______
   /"       )|"  \    /"  ||   _  "\ |"  \    /"  |     /""\       |   __ "\
  (:   \___/  \   \  //   |(. |_)  :) \   \  //   |    /    \      (. |__) :)
   \___  \    /\  \/.    ||:     \/   /\   \/.    |   /' /\  \     |:  ____/
    __/  \   |: \.        |(|  _  \  |: \.        |  //  __'  \    (|  /
   /" \   :) |.  \    /:  ||: |_)  :)|.  \    /:  | /   /  \   \  /|__/ \
  (_______/  |___|\__/|___|(_______/ |___|\__/|___|(___/    \___)(_______)
-----------------------------------------------------------------------------
SMBMap - Samba Share Enumerator v1.10.5 | Shawn Evans - ShawnDEvans@gmail.com
                     https://github.com/ShawnDEvans/smbmap

[*] Detected 1 hosts serving SMB                                                                                                  
[*] Established 1 SMB connections(s) and 1 authenticated session(s)                                                      
                                                                                                                             
[+] IP: {target_ip}:445

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Easy/Netmon/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Easy/Netmon/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
