---
id: challenge-the-lay-of-the-land-bca4fd
name: The Lay of the land
description: It is essential to be familiar with the environment where you have initial access to a compromised machine during a red team engagement. Therefore, performing reconnaissance and enumeration is a significant part, and the primary goal is to gather as much information as possible to be used in the next stage. With an initial foothold established, the post-exploitation process begins! This room introduces commonly-used concepts, technologies, and security products that we need to be aware of. In this room, the assumption is that we have already gained access to the machine, and we are ready to ex
category: web
triggers: [the lay of the land, sql_injection, unknown, lay, land]
tools: [curl, strings, file, nslookup]
artifacts: []
requires: [target]
auto: false
trusted: false
priority: 30
network: true
validation: imported
source_playbook: jesusgavancho-tryhackme-and-hackthebox-3b5ea0ca7578
source_type: challenge
version: 1.0.0
level: technique
depends_on: [web-category-overview]
references: [skill:web-category-overview]
created_at: 2026-12-20
updated_at: 2026-12-20
evaluation_status: unverified
---
# The Lay of the land

> Converted from a challenge write-up. **Reference only:** this is
> challenge-specific evidence, not a reusable technique. Keep
> `auto: false` and `trusted: false` unless a generic technique is
> extracted and separately tested.

**Source:** `jesusgavancho-tryhackme-and-hackthebox-3b5ea0ca7578.json` (`TECH-1A601E1D7FD34D5C`)
**Source validation:** `imported`

## When to use

- The Lay of the land
- sql_injection
- Unknown

## Steps

### 1. Network Infrastructure

Once arriving onto an unknown network, our first goal is to identify where we are and what we can get to. During the red team engagement, we need to understand what target system we are dealing with, what service the machine provides, what kind of network we are in. Thus, the enumeration of the compromised machine after getting initial access is the key to answering these questions. This task will discuss the common types of networks we may face during the engagement. Network segmentation is an Documented artifact: Command Prompt PS C:\Users\thm> netstat -na Active Connections Proto Local Address Foreign Address State TCP 0.0.0.0:80 0.0.0.0:0 LISTENING TCP 0.0.0.0:88 0.0.0.0:0 LISTENING TCP 0.0.0.0:135 0.0.0.0:0 LISTENING TCP 0.0.0.0:389 0.0.0.0:0 LISTENING

### 2. Network Infrastructure (command 2)

Once arriving onto an unknown network, our first goal is to identify where we are and what we can get to. During the red team engagement, we need to understand what target system we are dealing with, what service the machine provides, what kind of network we are in. Thus, the enumeration of the compromised machine after getting initial access is the key to answering these questions. This task will discuss the common types of networks we may face during the engagement. Network segmentation is an Documented artifact: Command Prompt PS C:\Users\thm> arp -a Interface: {target_ip} --- 0xa Internet Address Physical Address Type {target_ip} 02-c8-85-b5-5a-aa dynamic {target_ip} ff-ff-ff-ff-ff-ff static

### 3. Active Directory (AD) environment

What is the Active Directory (AD) environment? It is a Windows-based directory service that stores and provides data objects to the internal network environment. It allows for centralized management of authentication and authorization. The AD contains essential information about the network and the environment, including users, computers, printers, etc. For example, AD might have users' details such as job title, phone number, address, passwords, groups, permission, etc. The diagram is one possi Documented artifact: Powershell PS C:\Users\thm> systeminfo | findstr Domain OS Configuration: Primary Domain Controller Domain: thmdomain.com

**Expected:** shown above as server network), and then the AD clients are on a separate network where they can join the domain and use the AD services via the firewall.

### 4. Users and Groups Management

In this task, we will learn more about users and groups, especially within the Active Directory. Gathering information about the compromised machine is essential that could be used in the next stage. Account discovery is the first step once we have gained initial access to the compromised machine to understand what we have and what other accounts are in the system. An Active Directory environment contains various accounts with the necessary permissions, access, and roles for different purposes. Documented artifact: PowerShell PS C:\Users\thm> Get-ADUser -Filter * DistinguishedName : CN=Administrator,CN=Users,DC=thmredteam,DC=com Enabled : True GivenName : Name : Administrator ObjectClass : user ObjectGUID : 4094d220-fb71-4de1-b5b2-ba18f6583c65 SamAccountName : Administrator SID : S-1-5-21-1966530601-3185510712-10604624-500 Surname : UserPrincipalName : PS C:\Users\thm>

### 5. Users and Groups Management (command 2)

In this task, we will learn more about users and groups, especially within the Active Directory. Gathering information about the compromised machine is essential that could be used in the next stage. Account discovery is the first step once we have gained initial access to the compromised machine to understand what we have and what other accounts are in the system. An Active Directory environment contains various accounts with the necessary permissions, access, and roles for different purposes. Documented artifact: PowerShell PS C:\Users\thm> Get-ADUser -Filter * -SearchBase "CN=Users,DC=THMREDTEAM,DC=COM" DistinguishedName : CN=Administrator,CN=Users,DC=thmredteam,DC=com Enabled : True GivenName : Name : Administrator ObjectClass : user ObjectGUID : 4094d220-fb71-4de1-b5b2-ba18f6583c65 SamAccountName : Administrator SID : S-1-5-21-1966530601-3185510712-10604624-500 Surname : UserPrincipalName :

### 6. Users and Groups Management (command 3)

In this task, we will learn more about users and groups, especially within the Active Directory. Gathering information about the compromised machine is essential that could be used in the next stage. Account discovery is the first step once we have gained initial access to the compromised machine to understand what we have and what other accounts are in the system. An Active Directory environment contains various accounts with the necessary permissions, access, and roles for different purposes. Documented artifact: PS C:\Users\kkidd> Get-ADUser -Filter * -SearchBase "OU=THM,DC=THMREDTEAM,DC=COM" DistinguishedName : CN=Pierre Pittman,OU=THM,DC=thmredteam,DC=com GivenName : Pierre Name : Pierre Pittman ObjectClass : user ObjectGUID : 34febcdd-49dc-4160-b88e-7e6323f40dba SamAccountName : ppittman SID : S-1-5-21-1966530601-3185510712-10604624-1113 Surname : Pittman UserPrincipalName : ppittman@thmredteam.com DistinguishedName : CN=Dario Philips,OU=THM,DC=thmredteam,DC=com GivenName : Dario

### 7. Host Security Solution #1

Before performing further actions, we need to obtain general knowledge about the security solutions in place. Remember, it is important to enumerate antivirus and security detection methods on an endpoint in order to stay as undetected as possible and reduce the chance of getting caught. This task will discuss the common security solution used in corporate networks, divided into Host and Network security solutions. Host Security Solutions It is a set of software applications used to monitor and Documented artifact: PowerShell PS C:\Users\thm> wmic /namespace:\\root\securitycenter2 path antivirusproduct

### 8. Host Security Solution #1 (command 2)

Before performing further actions, we need to obtain general knowledge about the security solutions in place. Remember, it is important to enumerate antivirus and security detection methods on an endpoint in order to stay as undetected as possible and reduce the chance of getting caught. This task will discuss the common security solution used in corporate networks, divided into Host and Network security solutions. Host Security Solutions It is a set of software applications used to monitor and Documented artifact: PowerShell PS C:\Users\thm> Get-CimInstance -Namespace root/SecurityCenter2 -ClassName AntivirusProduct displayName : Bitdefender Antivirus instanceGuid : {BAF124F4-FA00-8560-3FDE-6C380446AEFB} pathToSignedProductExe : C:\Program Files\Bitdefender\Bitdefender Security\wscfix.exe pathToSignedReportingExe : C:\Program Files\Bitdefender\Bitdefender Security\bdservicehost.exe productState : 266240 timestamp : Wed, 15 Dec 2021 12:40:10 GMT PSComputerName : displayName : Windows D

### 9. Host Security Solution #1 (command 3)

Before performing further actions, we need to obtain general knowledge about the security solutions in place. Remember, it is important to enumerate antivirus and security detection methods on an endpoint in order to stay as undetected as possible and reduce the chance of getting caught. This task will discuss the common security solution used in corporate networks, divided into Host and Network security solutions. Host Security Solutions It is a set of software applications used to monitor and Documented artifact: PowerShell PS C:\Users\thm> Get-Service WinDefend Status Name DisplayName ------ ---- ----------- Running WinDefend Windows Defender Antivirus Service

### 10. Host Security Solution #2

In this task, we will keep discussing host security solutions. Security Event Logging and Monitoring By default, Operating systems log various activity events in the system using log files. The event logging feature is available to the IT system and network administrators to monitor and analyze important events, whether on the host or the network side. In cooperating networks, security teams utilize the logging event technique to track and investigate security incidents. There are various catego Documented artifact: PowerShell PS C:\Users\thm> Get-EventLog -List Max(K) Retain OverflowAction Entries Log ------ ------ -------------- ------- --- 512 7 OverwriteOlder 59 Active Directory Web Services 20,480 0 OverwriteAsNeeded 512 Application 512 0 OverwriteAsNeeded 170 Directory Service 102,400 0 OverwriteAsNeeded 67 DNS Server 20,480 0 OverwriteAsNeeded 4,345 System 15,360 0 OverwriteAsNeeded 1,692 Windows PowerShell

### 11. Host Security Solution #2 (command 2)

In this task, we will keep discussing host security solutions. Security Event Logging and Monitoring By default, Operating systems log various activity events in the system using log files. The event logging feature is available to the IT system and network administrators to monitor and analyze important events, whether on the host or the network side. In cooperating networks, security teams utilize the logging event technique to track and investigate security incidents. There are various catego Documented artifact: PowerShell PS C:\Users\thm> Get-Process | Where-Object { $_.ProcessName -eq "Sysmon" } Handles NPM(K) PM(K) WS(K) CPU(s) Id SI ProcessName ------- ------ ----- ----- ------ -- -- ----------- 373 15 20212 31716 3316 0 Sysmon

### 12. Host Security Solution #2 (command 3)

In this task, we will keep discussing host security solutions. Security Event Logging and Monitoring By default, Operating systems log various activity events in the system using log files. The event logging feature is available to the IT system and network administrators to monitor and analyze important events, whether on the host or the network side. In cooperating networks, security teams utilize the logging event technique to track and investigate security incidents. There are various catego Documented artifact: PowerShell PS C:\Users\thm> Get-CimInstance win32_service -Filter "Description = 'System Monitor service'" # or Get-Service | where-object {$_.DisplayName -like "*sysm*"}

_No executable command or code block was present in the source._

## Review checklist

- Replace challenge-specific paths, hostnames, hashes, and constants.
- Confirm the command works on a synthetic fixture.
- Set `auto: true` and `trusted: true` only after a successful test.
- Do not store live flags or credentials in this skill.
