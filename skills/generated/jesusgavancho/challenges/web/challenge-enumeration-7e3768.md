---
id: challenge-enumeration-7e3768
name: Enumeration
description: This room focuses on post-exploitation enumeration. In other words, we assume that we have successfully gained some form of access to a system. Moreover, we may have carried out privilege escalation; in other words, we might have administrator or root privileges on the target system. Some of the techniques and tools discussed in this room would still provide helpful output even with an unprivileged account, i.e., not root or administrator. If you are interested in privilege escalation, you can check the Windows Privilege Escalation room and the Linux PrivEsc room. Moreover, there are two handy
category: web
triggers: [enumeration, general, unknown]
tools: [nmap, python, file, git, dig]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-589afa383fb0
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# Enumeration

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-589afa383fb0.json` (`TECH-55C41ADB86F276D2`)
**Source validation:** `imported`

## When to use

- Enumeration
- general
- Unknown

## Steps

### 1. Introduction

This room focuses on post-exploitation enumeration. In other words, we assume that we have successfully gained some form of access to a system. Moreover, we may have carried out privilege escalation; in other words, we might have administrator or root privileges on the target system. Some of the techniques and tools discussed in this room would still provide helpful output even with an unprivileged account, i.e., not root or administrator. If you are interested in privilege escalation, you can c Documented artifact: Terminal user@TryHackMe$ Microsoft Windows [Version 10.0.17763.2928] (c) 2018 Microsoft Corporation. All rights reserved. strategos@RED-WIN-ENUM C:\Users\strategos>powershell.exe Windows PowerShell Copyright (C) Microsoft Corporation. All rights reserved. PS C:\Users\strategos>

**Expected:** output even with an unprivileged account, i.

### 2. Linux Enumeration

This task focuses on enumerating a Linux machine after accessing a shell, such as bash. Although some commands provide information on more than one area, we tried to group the commands into four categories depending on the information we expect to acquire. System Users Networking Running Services We recommend that you click "Start AttackBox" and "Start Machine" so that you can experiment and answer the questions at the end of this task. System On a Linux system, we can get more information about Documented artifact: Terminal user@TryHackMe$ hostname rpm-red-enum.thm

**Expected:** Terminal user@TryHackMe$ ls /etc/*-release /etc/centos-release /etc/os-release /etc/redhat-release /etc/system-release $ cat /etc/os-release NAME="CentOS Linux" VERSION="7 (Core)" [...] ... Terminal user@TryHackMe$ ls /etc/*-release /etc/fedora-release@ /etc/os-release@ /etc/redhat-release@ /etc/system-release@ $ cat /etc/os-release NAME="Fedora Linux" VERSION="36 (Workstation Edition)" [...] ... Terminal user@TryHackMe$ cat /etc/passwd root:x:0:0:root:/root:/bin/bash [...] michael:x:1001:1001::

### 3. Linux Enumeration (command 2)

This task focuses on enumerating a Linux machine after accessing a shell, such as bash. Although some commands provide information on more than one area, we tried to group the commands into four categories depending on the information we expect to acquire. System Users Networking Running Services We recommend that you click "Start AttackBox" and "Start Machine" so that you can experiment and answer the questions at the end of this task. System On a Linux system, we can get more information about Documented artifact: user@TryHackMe$ ls -lh /var/mail/ total 4.0K -rw-rw----. 1 jane mail 0 May 18 14:15 jane -rw-rw----. 1 michael mail 0 May 18 14:13 michael -rw-rw----. 1 peter mail 0 May 18 14:14 peter -rw-rw----. 1 randa mail 0 May 18 14:15 randa -rw-------. 1 root mail 639 May 19 07:37 root

**Expected:** Terminal user@TryHackMe$ ls /etc/*-release /etc/centos-release /etc/os-release /etc/redhat-release /etc/system-release $ cat /etc/os-release NAME="CentOS Linux" VERSION="7 (Core)" [...] ... Terminal user@TryHackMe$ ls /etc/*-release /etc/fedora-release@ /etc/os-release@ /etc/redhat-release@ /etc/system-release@ $ cat /etc/os-release NAME="Fedora Linux" VERSION="36 (Workstation Edition)" [...] ... Terminal user@TryHackMe$ cat /etc/passwd root:x:0:0:root:/root:/bin/bash [...] michael:x:1001:1001::

### 4. Linux Enumeration (command 3)

This task focuses on enumerating a Linux machine after accessing a shell, such as bash. Although some commands provide information on more than one area, we tried to group the commands into four categories depending on the information we expect to acquire. System Users Networking Running Services We recommend that you click "Start AttackBox" and "Start Machine" so that you can experiment and answer the questions at the end of this task. System On a Linux system, we can get more information about Documented artifact: user@TryHackMe$ who root tty1 2022-05-18 13:24 jane pts/0 2022-05-19 07:17 ({target_ip}) peter pts/1 2022-05-19 07:13 ({target_ip})

**Expected:** Terminal user@TryHackMe$ ls /etc/*-release /etc/centos-release /etc/os-release /etc/redhat-release /etc/system-release $ cat /etc/os-release NAME="CentOS Linux" VERSION="7 (Core)" [...] ... Terminal user@TryHackMe$ ls /etc/*-release /etc/fedora-release@ /etc/os-release@ /etc/redhat-release@ /etc/system-release@ $ cat /etc/os-release NAME="Fedora Linux" VERSION="36 (Workstation Edition)" [...] ... Terminal user@TryHackMe$ cat /etc/passwd root:x:0:0:root:/root:/bin/bash [...] michael:x:1001:1001::

### 5. Windows Enumeration

In this task, we assume you have access to cmd on a Microsoft Windows host. You might have gained this access by exploiting a vulnerability and getting a shell or a reverse shell. You may also have installed a backdoor or set up an SSH server on a system you exploited. In all cases, the commands below require cmd to run. In this task, we focus on enumerating an MS Windows host. For enumerating MS Active directory, you are encouraged to check the Enumerating Active Directory room. If you are inte Documented artifact: Terminal C:\>wmic qfe get Caption, Description Caption Description http://support.microsoft.com/?kbid=5013630 Update https://support.microsoft.com/help/5013944 Security Update Update

**Expected:** Terminal C:\>systeminfo Host Name: WIN-SERVER-CLI OS Name: Microsoft Windows Server 2022 Standard OS Version: 10.0.20348 N/A Build 20348 OS Manufacturer: Microsoft Corporation [...] Hotfix(s): 3 Hotfix(s) Installed. [01]: KB5013630 [02]: KB5013944 [03]: KB5012673 Network Card(s): 1 NIC(s) Installed. [01]: Intel(R) 82574L Gigabit Network Connection [...] ... Terminal C:\>net start These Windows services are started: Base Filtering Engine Certificate Propagation Client License Service (ClipSVC) CO

### 6. Windows Enumeration (command 2)

In this task, we assume you have access to cmd on a Microsoft Windows host. You might have gained this access by exploiting a vulnerability and getting a shell or a reverse shell. You may also have installed a backdoor or set up an SSH server on a system you exploited. In all cases, the commands below require cmd to run. In this task, we focus on enumerating an MS Windows host. For enumerating MS Active directory, you are encouraged to check the Enumerating Active Directory room. If you are inte Documented artifact: Terminal C:\>net user User accounts for \\WIN-SERVER-CLI ------------------------------------------------------------------------------- Administrator DefaultAccount Guest michael peter strategos WDAGUtilityAccount The command completed successfully.

**Expected:** Terminal C:\>systeminfo Host Name: WIN-SERVER-CLI OS Name: Microsoft Windows Server 2022 Standard OS Version: 10.0.20348 N/A Build 20348 OS Manufacturer: Microsoft Corporation [...] Hotfix(s): 3 Hotfix(s) Installed. [01]: KB5013630 [02]: KB5013944 [03]: KB5012673 Network Card(s): 1 NIC(s) Installed. [01]: Intel(R) 82574L Gigabit Network Connection [...] ... Terminal C:\>net start These Windows services are started: Base Filtering Engine Certificate Propagation Client License Service (ClipSVC) CO

### 7. Windows Enumeration (command 3)

In this task, we assume you have access to cmd on a Microsoft Windows host. You might have gained this access by exploiting a vulnerability and getting a shell or a reverse shell. You may also have installed a backdoor or set up an SSH server on a system you exploited. In all cases, the commands below require cmd to run. In this task, we focus on enumerating an MS Windows host. For enumerating MS Active directory, you are encouraged to check the Enumerating Active Directory room. If you are inte Documented artifact: Terminal C:\>net localgroup administrators Alias name administrators Comment Administrators have complete and unrestricted access to the computer/domain Members ------------------------------------------------------------------------------- Administrator michael peter strategos The command completed successfully.

**Expected:** Terminal C:\>systeminfo Host Name: WIN-SERVER-CLI OS Name: Microsoft Windows Server 2022 Standard OS Version: 10.0.20348 N/A Build 20348 OS Manufacturer: Microsoft Corporation [...] Hotfix(s): 3 Hotfix(s) Installed. [01]: KB5013630 [02]: KB5013944 [03]: KB5012673 Network Card(s): 1 NIC(s) Installed. [01]: Intel(R) 82574L Gigabit Network Connection [...] ... Terminal C:\>net start These Windows services are started: Base Filtering Engine Certificate Propagation Client License Service (ClipSVC) CO

### 8. DNS, SMB, and SNMP

As we cover enumeration, it is a good idea to touch on DNS, SMB, and SNMP. DNS We are all familiar with Domain Name System (DNS) queries where we can look up A, AAAA, CName, and TXT records, among others. If you want to brush up on your DNS knowledge, we suggest you visit the DNS in Detail room. If we can get a “copy” of all the records that a DNS server is responsible for answering, we might discover hosts we didn’t know existed. One easy way to try DNS zone transfer is via the dig command. If Documented artifact: Terminal user@TryHackMe$ net share Share name Resource Remark ------------------------------------------------------------------------------- C$ C:\ Default share IPC$ Remote IPC ADMIN$ C:\Windows Remote Admin Internal C:\Internal Files Internal Documents Users C:\Users The command completed successfully.

**Expected:** *<REDACTED_FLAG>* ### More Tools for Windows In this room, our focus has been on command-line built-in tools readily available on any modern MS Windows system. We didn’t cover Graphical User Interface (GUI) tools; moreover, we didn’t cover any programs requiring additional downloading and installation steps. This task mentions three options that are not built-in command-line tools: Sysinternals Suite Process Hacker GhostPack Seatbelt Sysinternals Suite The Sysinternals Suite is a group of comman

### 9. DNS, SMB, and SNMP (command 2)

As we cover enumeration, it is a good idea to touch on DNS, SMB, and SNMP. DNS We are all familiar with Domain Name System (DNS) queries where we can look up A, AAAA, CName, and TXT records, among others. If you want to brush up on your DNS knowledge, we suggest you visit the DNS in Detail room. If we can get a “copy” of all the records that a DNS server is responsible for answering, we might discover hosts we didn’t know existed. One easy way to try DNS zone transfer is via the dig command. If Documented artifact: Terminal git clone https://gitlab.com/kalilinux/packages/snmpcheck.git cd snmpcheck/ gem install snmp chmod +x snmpcheck-1.9.rb

**Expected:** *<REDACTED_FLAG>* ### More Tools for Windows In this room, our focus has been on command-line built-in tools readily available on any modern MS Windows system. We didn’t cover Graphical User Interface (GUI) tools; moreover, we didn’t cover any programs requiring additional downloading and installation steps. This task mentions three options that are not built-in command-line tools: Sysinternals Suite Process Hacker GhostPack Seatbelt Sysinternals Suite The Sysinternals Suite is a group of comman

### 10. DNS, SMB, and SNMP (command 3)

As we cover enumeration, it is a good idea to touch on DNS, SMB, and SNMP. DNS We are all familiar with Domain Name System (DNS) queries where we can look up A, AAAA, CName, and TXT records, among others. If you want to brush up on your DNS knowledge, we suggest you visit the DNS in Detail room. If we can get a “copy” of all the records that a DNS server is responsible for answering, we might discover hosts we didn’t know existed. One easy way to try DNS zone transfer is via the dig command. If Documented artifact: ┌──(kali㉿kali)-[~] └─$ dig -t AXFR redteam.thm @{target_ip} ; > DiG 9.18.4-2-Debian > -t AXFR redteam.thm @{target_ip} ;; global options: +cmd redteam.thm. 3600 IN SOA red-win-enum. hostmaster. 5 900 600 86400 3600 redteam.thm. 3600 IN NS red-win-enum. first.redteam.thm. 3600 IN A {target_ip} flag.redteam.thm. 3600 IN TXT "<REDACTED_FLAG>" second.redteam.thm. 3600 IN A {target_ip} tryhackme.redteam.thm. 3600 IN CNAME tryhackme.com. redteam.thm. 3600 IN SOA red-win-enum. host

**Expected:** *<REDACTED_FLAG>* ### More Tools for Windows In this room, our focus has been on command-line built-in tools readily available on any modern MS Windows system. We didn’t cover Graphical User Interface (GUI) tools; moreover, we didn’t cover any programs requiring additional downloading and installation steps. This task mentions three options that are not built-in command-line tools: Sysinternals Suite Process Hacker GhostPack Seatbelt Sysinternals Suite The Sysinternals Suite is a group of comman

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
