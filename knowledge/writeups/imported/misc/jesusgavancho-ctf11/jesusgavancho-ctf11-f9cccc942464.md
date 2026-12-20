# Nmap

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-E704E16DEB52C027`
> Repository: jesusgavancho/ctf11
> Original path: Hackthebox/Soluciones/Machines/Hard/RustyKey/Walkthrough.md
> Source: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Hard/RustyKey/Walkthrough.md
> License: MIT
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** CTF 11
**Difficulty:** 

## Description

It is very suitable as a hard machine. I think the main thing that surprised me in the foothold was Timeroasting to hash leak, because I didn't see any useful information in the initial default user enumeration. There are also restrictions on protected objects. When I first tried it, I suspected that it was my network problem, but it was actually because it was restricted by security. For the subsequent privilege escalation, AddAllowedToAct is an exploit point that I rarely encounter. Setting IT-COMPUTER$3 to pretend to be a DC and then conducting RBCD attacks is indeed very unique and interesting.

## Concept

It is very suitable as a hard machine. I think the main thing that surprised me in the foothold was Timeroasting to hash leak, because I didn't see any useful information in the initial default user enumeration. There are also restrictions on protected objects. When I first tried it, I suspected that it was my network problem, but it was actually because it was restricted by security. For the subsequent privilege escalation, AddAllowedToAct is an exploit point that I rarely encounter. Setting IT-COMPUTER$3 to pretend to be a DC and then conducting RBCD attacks is indeed very unique and interesting.

## Objective

Reproduce the documented solution for Nmap and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2
- Documented command 3
- Documented command 4

## Tools

nmap, netcat, python, file, hashcat, crackmapexec, impacket, bloodhound, evil-winrm

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

```bash
# Nmap 7.95 scan initiated Fri Jul 18 14:29:24 2025 as: /usr/lib/nmap/nmap --privileged -sC -sV -Pn -oN ./nmap.txt {target_ip}
Nmap scan report for {target_ip}
Host is up (0.50s latency).
Not shown: 988 closed tcp ports (reset)
PORT     STATE SERVICE       VERSION
53/tcp   open  domain        Simple DNS Plus
88/tcp   open  kerberos-sec  Microsoft Windows Kerberos (server time: 2025-07-18 12:38:48Z)
135/tcp  open  msrpc         Microsoft Windows RPC
139/tcp  open  netbios-ssn   Microsoft Windows netbios-ssn
389/tcp  open  ldap          Microsoft Windows Active Directory LDAP (Domain: rustykey.htb0., Site: Default-First-Site-Name)
445/tcp  open  microsoft-ds?
464/tcp  open  kpasswd5?
593/tcp  open  ncacn_http    Microsoft Windows RPC over HTTP 1.0
636/tcp  open  tcpwrapped
3268/tcp open  ldap          Microsoft Windows Active Directory LDAP (Domain: rustykey.htb0., Site: Default-First-Site-Name)
3269/tcp open  tcpwrapped
5985/tcp open  http          Microsoft HTTPAPI httpd 2.0 (SSDP/UPnP)
|_http-title: Not Found
|_http-server-header: Microsoft-HTTPAPI/2.0
Service Info: Host: DC; OS: Windows; CPE: cpe:/o:microsoft:windows

Host script results:
|_clock-skew: -1h58m49s
| smb2-time:
|   date: 2025-07-18T12:39:21
|_  start_date: N/A
| smb2-security-mode:
|   3:1:1:
|_    Message signing enabled and required

Service detection performed. Please report any incorrect results at https://nmap.org/submit/ .
# Nmap done at Fri Jul 18 14:38:29 2025 -- 1 IP address (1 host up) scanned in 545.19 seconds
```

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Machine Information

As is common in real life Windows pentests, you will start the RustyKey box with credentials for the following account: rr.parker / 8#t5HE8L!W3A

### exploitation: Documented command 3

Run the documented command 3 and inspect its output.

Documented artifact:
┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey]
└─$ nxc smb {target_ip} -u 'rr.parker' -p '8#t5HE8L!W3A'                                                                                                          
SMB         {target_ip}     445    {target_ip}      [*]  x64 (name:{target_ip}) (domain:{target_ip}) (signing:True) (SMBv1:False) (NTLM:False)
SMB         {target_ip}     445    {target_ip}      [-] {target_ip}\rr.parker:8#t5HE8L!W3A STATUS_NOT_SUPPORTED 
                                                                                                                                                                                
┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey]
└─$ nxc ldap {target_ip} -u 'rr.parker' -p '8#t5HE8L!W3A'
LDAP        {target_ip}     389    DC               [*] None (name:DC) (domain:rustykey.htb)
LDAP        {target_ip}     389    DC               [-] rustykey.htb\rr.parker:8#t5HE8L!W3A STATUS_NOT_SUPPORTED

### exploitation: Documented command 4

Run the documented command 4 and inspect its output.

```bash
/etc/krb5.conf
[libdefaults]
    default_realm = RUSTYKEY.HTB
    dns_lookup_realm = false
    dns_lookup_kdc = false
    ticket_lifetime = 24h
    forwardable = true

[realms]
    RUSTYKEY.HTB = {
        kdc = {target_ip}
    }

[domain_realm]
    .rustykey.htb = RUSTYKEY.HTB
    rustykey.htb = RUSTYKEY.HTB
```

### exploitation: Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** ┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey]
└─$ impacket-getTGT rustykey.htb/'rr.parker':'8#t5HE8L!W3A'
Impacket v0.13.0.dev0 - Copyright Fortra, LLC and its affiliated companies 

[*] Saving ticket in rr.parker.ccache

┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey]
└─$ export KRB5CCNAME=rr.parker.ccache

### exploitation: Documented command 6

Run the documented command 6 and inspect its output.

Documented artifact:
┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey]
└─$ nxc ldap {target_ip} -u 'rr.parker' -p '8#t5HE8L!W3A' -k --users
LDAP        {target_ip}     389    DC               [*] None (name:DC) (domain:rustykey.htb)
LDAP        {target_ip}     389    DC               [+] rustykey.htb\rr.parker:8#t5HE8L!W3A 
LDAP        {target_ip}     389    DC               [*] Enumerated 11 domain users: rustykey.htb
LDAP        {target_ip}     389    DC               -Username-                    -Last PW Set-       -BadPW-  -Description-                                               
LDAP        {target_ip}     389    DC               Administrator                 2025-06-04 22:52:22 0        Built-in account for administering the computer/domain      
LDAP        {target_ip}     389    DC               Guest                                      0        Built-in account for guest access to the computer/domain    
LDAP        {target_ip}     389    DC               krbtgt                        2024-12-27 00:53:40 0        Key Distribution Center Service Account                     
LDAP        {target_ip}     389    DC               rr.parker                     2025-06-04 22:54:15 0

## Source

- Repository: `jesusgavancho/ctf11`
- Path: `Hackthebox/Soluciones/Machines/Hard/RustyKey/Walkthrough.md`
- Commit: `01e0979f6ff8b9a2c2e1c1184691caa743fb06ba`
- URL: https://github.com/jesusgavancho/ctf11/blob/01e0979f6ff8b9a2c2e1c1184691caa743fb06ba/Hackthebox/Soluciones/Machines/Hard/RustyKey/Walkthrough.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
