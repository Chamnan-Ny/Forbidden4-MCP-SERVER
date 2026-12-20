---
id: challenge-nmap-62e389
name: Nmap (f258a4)
description: It is very suitable as a hard machine. I think the main thing that surprised me in the foothold was Timeroasting to hash leak, because I didn't see any useful information in the initial default user enumeration. There are also restrictions on protected objects. When I first tried it, I suspected that it was my network problem, but it was actually because it was restricted by security. For the subsequent privilege escalation, AddAllowedToAct is an exploit point that I rarely encounter. Setting IT-COMPUTER$3 to pretend to be a DC and then conducting RBCD attacks is indeed very unique and interes
category: misc
triggers: [nmap, encoding, ctf 11]
tools: [nmap, netcat, python, file, hashcat, evil-winrm]
artifacts: [.txt, .conf]
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-ctf11-f9cccc942464
source_type: challenge
version: 1.0.0
level: technique
depends_on: [misc-category-overview]
references: [skill:misc-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
optional_tools: [crackmapexec, impacket, bloodhound]
---
# Nmap

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-ctf11-f9cccc942464.json` (`TECH-E704E16DEB52C027`)
**Source validation:** `imported`

## When to use

- Nmap
- encoding
- CTF 11

## Steps

### 1. Documented command 1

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

### 2. Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** Machine Information As is common in real life Windows pentests, you will start the RustyKey box with credentials for the following account: rr.parker / 8#t5HE8L!W3A

### 3. Documented command 3

Run the documented command 3 and inspect its output. Documented artifact: ┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey] └─$ nxc smb {target_ip} -u 'rr.parker' -p '8#t5HE8L!W3A' SMB {target_ip} 445 {target_ip} [*] x64 (name:{target_ip}) (domain:{target_ip}) (signing:True) (SMBv1:False) (NTLM:False) SMB {target_ip} 445 {target_ip} [-] {target_ip}\rr.parker:8#t5HE8L!W3A STATUS_NOT_SUPPORTED ┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey] └─$ nxc ldap {target_ip} -u 'rr.parker' -p '8#t5HE8L!W3A' LDAP {target_ip} 389 DC [*] None (name:DC) (domain:rustykey.htb) LDAP {target_ip} 389 DC [-] rustykey.htb\rr.parker:8#t5HE8L!W3A STATUS_NOT_SUPPORTED

### 4. Documented command 4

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

### 5. Documented command 5

Run the documented command 5 and inspect its output.

**Expected:** ┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey] └─$ impacket-getTGT rustykey.htb/'rr.parker':'8#t5HE8L!W3A' Impacket v0.13.0.dev0 - Copyright Fortra, LLC and its affiliated companies [*] Saving ticket in rr.parker.ccache ┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey] └─$ export KRB5CCNAME=rr.parker.ccache

### 6. Documented command 6

Run the documented command 6 and inspect its output. Documented artifact: ┌──(wither㉿localhost)-[~/Templates/htb-labs/RustyKey] └─$ nxc ldap {target_ip} -u 'rr.parker' -p '8#t5HE8L!W3A' -k --users LDAP {target_ip} 389 DC [*] None (name:DC) (domain:rustykey.htb) LDAP {target_ip} 389 DC [+] rustykey.htb\rr.parker:8#t5HE8L!W3A LDAP {target_ip} 389 DC [*] Enumerated 11 domain users: rustykey.htb LDAP {target_ip} 389 DC -Username- -Last PW Set- -BadPW- -Description- LDAP {target_ip} 389 DC Administrator 2025-06-04 22:52:22 0 Built-in account for administering the computer/domain LDAP {target_ip} 389 DC Guest 0 Built-in account for guest access to the computer/domain LDAP {target_ip} 389 DC krbtgt 2024-12-27 00:53:40 0 Key Distribution Center Service Account LDAP {target_ip} 389 DC rr.parker 2025-06-04 22:54:15 0

## Placeholders to review

`PORT`, `STATE`, `SERVICE`, `VERSION`, `RPC`, `HTTPAPI`, `SSDP`, `CPE`, `RUSTYKEY`, `HTB`

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
